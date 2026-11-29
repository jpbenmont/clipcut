"""Accounts and sign-in: email + password, Sign in with Google, and session cookies."""
import collections
import hashlib
import hmac
import re
import secrets
import threading
import time
from urllib.parse import urlencode

import httpx
import sqlalchemy as sa

from . import config, db

COOKIE = "peakcut_session"
DEVICE_COOKIE = "cc_dev"
# No commas, semicolons, quotes, brackets or backslashes: in an email header those turn one address into several.
EMAIL_RE = re.compile(r"^[^@\s,;:<>\"()\[\]\\]{1,64}@[^@\s,;:<>\"()\[\]\\]{1,180}\.[A-Za-z]{2,24}$")
_SCRYPT = {"n": 2 ** 15, "r": 8, "p": 1}
_states: dict = {}            # one-time values for the Google redirect: state -> (created, next path)
_attempts = collections.defaultdict(collections.deque)
_lock = threading.Lock()
_dev_key = None


class AuthError(ValueError):
    pass


class SignupLimitError(AuthError):
    pass


# ---------------------------------------------------------------- passwords
def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    h = hashlib.scrypt(password.encode(), salt=salt, dklen=32, maxmem=64 * 1024 * 1024, **_SCRYPT)
    return f"scrypt${_SCRYPT['n']}${_SCRYPT['r']}${_SCRYPT['p']}${salt.hex()}${h.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        _, n, r, p, salt, h = stored.split("$")
        got = hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt), dklen=32, maxmem=64 * 1024 * 1024,
                             n=int(n), r=int(r), p=int(p))
        return hmac.compare_digest(got.hex(), h)
    except Exception:  # noqa: BLE001
        return False


_DUMMY = hash_password(secrets.token_hex(8))  # checked when the email is unknown, so timing does not reveal which emails exist


def _check_password_rules(password: str):
    if len(password) < 8:
        raise AuthError("Use a password of at least 8 characters.")
    if len(password) > 200:
        raise AuthError("That password is too long.")


# ---------------------------------------------------------------- strict real-email & lead-profile validation
_DISPOSABLE_DOMAINS = {
    "mailinator.com", "mailinator.net", "mailinator2.com", "guerrillamail.com", "guerrillamail.info",
    "guerrillamail.net", "guerrillamail.org", "guerrillamail.biz", "guerrillamail.de", "sharklasers.com",
    "grr.la", "pokemail.net", "spam4.me", "tempmail.com", "temp-mail.org", "temp-mail.io", "temp-mail.de",
    "10minutemail.com", "10minutemail.net", "10minutemail.org", "10minemail.com", "yopmail.com", "yopmail.fr",
    "yopmail.net", "cool.fr.nf", "jetable.fr.nf", "nospam.ze.tc", "nomail.xl.cx", "mega.zik.dj", "speed.1s.fr",
    "courriel.fr.nf", "moncourrier.fr.nf", "monemail.fr.nf", "monmail.fr.nf", "throwawaymail.com",
    "trashmail.com", "trashmail.me", "trashmail.net", "trashmail.org", "trash-mail.com", "dispostable.com",
    "getnada.com", "nada.email", "maildrop.cc", "fakeinbox.com", "mohmal.com", "emailondeck.com", "mintemail.com",
    "mytemp.email", "mailnesia.com", "spamgourmet.com", "burnermail.io", "inboxkitten.com", "discard.email",
    "mailcatch.com", "tempail.com", "tmpmail.org", "tmpmail.net", "moakt.com", "dropmail.me", "harakirimail.com",
    "crazymailing.com", "incognitomail.org", "anonbox.net", "luxusmail.org", "byom.de", "tmail.ws",
    "emailfake.com", "generator.email", "fakemailgenerator.com", "armyspy.com", "cuvox.de", "dayrep.com",
    "einrot.com", "fleckens.hu", "gustr.com", "jourrapide.com", "rhyta.com", "superrito.com", "teleworm.us",
    "e4ward.com", "getairmail.com", "spambog.com", "zetmail.com", "wegwerfmail.de", "nowmymail.com",
    "meltmail.com", "mailforspam.com", "mailtemp.info", "tempr.email", "disposablemail.com", "1secmail.com",
    "1secmail.org", "1secmail.net", "txcct.com", "laafd.com", "vjuum.com", "ezztt.com", "icznn.com",
}
_FAKE_DOMAINS = {
    "example.com", "example.org", "example.net", "test.com", "test.org", "test.net", "fake.com", "fake.email",
    "asdf.com", "qwerty.com", "abc.com", "xyz.com", "none.com", "null.com", "na.com", "noemail.com",
    "nobody.com", "dummy.com", "sample.com", "localhost", "invalid", "local", "temp.com", "spam.com",
}
_GENERIC_LOCALS = {
    "test", "testing", "test1", "test123", "fake", "fakeemail", "dummy", "asdf", "asdfasdf", "qwerty",
    "1234", "12345", "123456", "12345678", "noreply", "no-reply", "donotreply", "none", "null", "na",
    "example", "sample", "demo", "temp", "trash", "spam", "guest", "user", "admin", "root", "nobody",
    "anonymous", "anon", "abc", "xyz", "aaa", "aaaa", "aaaaa", "xxx",
}
_COMMON_PROVIDERS = {"gmail.com", "googlemail.com", "yahoo.com", "outlook.com", "hotmail.com", "live.com", "icloud.com", "proton.me", "protonmail.com", "zoho.com"}
_mx_cache: dict = {}        # domain -> (checked_at, ok_bool)


def _has_working_mx(domain: str) -> bool:
    """Verify the email domain actually exists and publishes MX mail records via DNS-over-HTTPS."""
    import socket
    now = time.time()
    cached = _mx_cache.get(domain)
    if cached and now - cached[0] < 3600:
        return cached[1]
    if len(_mx_cache) > 5000:
        _mx_cache.clear()
    for url in (f"https://cloudflare-dns.com/dns-query?name={domain}&type=MX",
                f"https://dns.google/resolve?name={domain}&type=MX"):
        try:
            r = httpx.get(url, headers={"Accept": "application/dns-json"}, timeout=3.0)
            if r.status_code != 200:
                continue
            data = r.json()
            status = data.get("Status")
            if status == 3:     # NXDOMAIN: domain does not exist
                _mx_cache[domain] = (now, False)
                return False
            answers = data.get("Answer") or []
            # RFC 7505 null MX ("0 .") and loopback targets cannot receive real internet mail
            mx_hosts = [a.get("data", "").strip() for a in answers if a.get("type") == 15]
            valid_mx = any(h and not h.endswith(" .") and h != "."
                           and not any(b in h.lower() for b in ("localhost", "127.0.0.1", "0.0.0.0"))
                           for h in mx_hosts)
            if valid_mx:
                _mx_cache[domain] = (now, True)
                return True
            if status == 0 and not mx_hosts:
                # RFC 5321 fallback: check A record only if domain exists; reject if no A record either
                a_r = httpx.get(url.replace("type=MX", "type=A"), headers={"Accept": "application/dns-json"}, timeout=3.0)
                has_a = a_r.status_code == 200 and bool(a_r.json().get("Answer"))
                _mx_cache[domain] = (now, has_a)
                return has_a
            _mx_cache[domain] = (now, False)
            return False
        except Exception:  # noqa: BLE001
            continue
    # Offline / DoH unreachable fallback: check system DNS resolution
    try:
        socket.getaddrinfo(domain, None)
        return True
    except socket.gaierror:
        return False


def _canonical_email(email: str) -> str:
    local, domain = email.strip().lower().split("@", 1)
    if domain in ("gmail.com", "googlemail.com"):
        local = local.split("+", 1)[0].replace(".", "")
        domain = "gmail.com"
    return f"{local}@{domain}"


def validate_real_email(email: str, strict: bool = False) -> str:
    email = (email or "").strip().lower()
    if not EMAIL_RE.match(email):
        raise AuthError("Enter a valid email address.")
    if not strict:
        return email
    local, domain = email.split("@", 1)
    if "+" in local:
        raise AuthError("Email aliases with '+' are not allowed. Use your primary email address.")
    base_local = local.split("+", 1)[0]
    alnum_local = re.sub(r"[^a-z0-9]", "", base_local)
    if domain in _FAKE_DOMAINS or domain.endswith((".test", ".example", ".invalid", ".local", ".localhost")):
        raise AuthError("Please enter your real, existing email address (generic or test domains are not allowed).")
    if domain in _DISPOSABLE_DOMAINS or any(domain.endswith("." + d) for d in _DISPOSABLE_DOMAINS):
        raise AuthError("Temporary or disposable email addresses are not allowed. Use a permanent, working email.")
    if base_local in _GENERIC_LOCALS or alnum_local in _GENERIC_LOCALS or (len(alnum_local) >= 4 and len(set(alnum_local)) == 1):
        raise AuthError("Generic or placeholder email addresses (like test@ or fake@) are not allowed. Use your real email.")
    if domain in _COMMON_PROVIDERS and len(alnum_local) < 3:
        raise AuthError("Please enter your real, working email address.")
    if domain in ("gmail.com", "googlemail.com") and alnum_local.isdigit():
        raise AuthError("Please enter your real, working email address.")
    if config.CHECK_EMAIL_MX and not _has_working_mx(domain):
        raise AuthError("That email domain cannot receive emails. Please check for typos or use a working email address.")
    return email


def clean_whatsapp(raw: str, required: bool = False) -> str:
    s = re.sub(r"[\s\-().]+", "", str(raw or "").strip())
    if not s:
        if required:
            raise AuthError("Enter your WhatsApp number with country code (e.g. +91 9876543210).")
        return ""
    if s.startswith("00"):
        s = "+" + s[2:]
    digits = s[1:] if s.startswith("+") else s
    if not digits.isdigit() or not (7 <= len(digits) <= 15):
        raise AuthError("Enter a valid WhatsApp number with country code (7 to 15 digits).")
    if len(set(digits)) <= 2 or digits in ("1234567890", "0123456789", "9876543210", "123456789"):
        raise AuthError("Please enter a real WhatsApp number.")
    return "+" + digits


def clean_country(raw: str, required: bool = False) -> str:
    s = re.sub(r"\s+", " ", str(raw or "").strip())[:80]
    if not s:
        if required:
            raise AuthError("Select your country.")
        return ""
    if len(s) < 2:
        raise AuthError("Enter a valid country name.")
    return s


def clean_purpose(raw: str, required: bool = False) -> str:
    s = re.sub(r"\s+", " ", str(raw or "").strip())[:300]
    if not s:
        if required:
            raise AuthError("Tell us why you are using Clip Cut.")
        return ""
    if len(s) < 3:
        raise AuthError("Please describe briefly why you are using Clip Cut.")
    return s


def save_profile(uid: str, whatsapp: str = "", country: str = "", purpose: str = "", source: str = "",
                 signup_ip: str = "", signup_agent: str = ""):
    now = time.time()
    vals = {
        "whatsapp": str(whatsapp or "")[:32],
        "country": str(country or "")[:80],
        "purpose": str(purpose or "")[:300],
        "source": str(source or "")[:200],
        "signup_ip": str(signup_ip or "")[:64],
        "signup_agent": str(signup_agent or "")[:300],
        "updated_at": now,
    }
    with db.engine.begin() as c:
        row = c.execute(sa.select(db.user_profiles.c.user_id).where(db.user_profiles.c.user_id == uid)).first()
        if row:
            keep = {k: v for k, v in vals.items() if v or k == "updated_at"}
            c.execute(db.user_profiles.update().where(db.user_profiles.c.user_id == uid).values(**keep))
        else:
            c.execute(db.user_profiles.insert().values(user_id=uid, **vals))


def get_profile(uid: str) -> dict:
    with db.engine.connect() as c:
        r = c.execute(sa.select(db.user_profiles).where(db.user_profiles.c.user_id == uid)).first()
    if not r:
        return {"whatsapp": "", "country": "", "purpose": "", "source": "", "signup_ip": "", "signup_agent": ""}
    return {"whatsapp": r.whatsapp, "country": r.country, "purpose": r.purpose, "source": r.source,
            "signup_ip": r.signup_ip, "signup_agent": r.signup_agent}


# ---------------------------------------------------------------- rate limiting (per address and per email)
def throttle(key: str, limit: int, window: int):
    """Raise if `key` has been used more than `limit` times in the last `window` seconds."""
    now, key = time.time(), key[:200]
    with _lock:
        if len(_attempts) > 20000:     # never let the store of attempts grow without limit
            for k in [k for k, v in _attempts.items() if not v or v[-1] < now - 3600]:
                del _attempts[k]
        q = _attempts[key]
        while q and q[0] < now - window:
            q.popleft()
        if len(q) >= limit:
            raise AuthError("Too many attempts. Wait a few minutes and try again.")
        q.append(now)


# ---------------------------------------------------------------- users
def public(u) -> dict:
    return {"id": u.id, "email": u.email, "name": u.name or u.email.split("@")[0], "is_admin": bool(u.is_admin),
            "role": "admin" if u.is_admin else "user",
            "has_password": bool(u.password_hash), "google": bool(u.google_sub), "created_at": u.created_at,
            "verified": is_verified(u.id), "photo": _photo_stamp(u.id)}


def _photo_stamp(uid: str) -> int:
    p = photo(uid)
    if not p:
        return 0
    if len(_photos[uid]) < 3:
        _photos[uid] = (*_photos[uid], int(p[0].stat().st_mtime))
    return _photos[uid][2]


# ---------------------------------------------------------------- email ownership and one-time links
_verified: set = set()      # confirmed emails never become unconfirmed, so a yes can be remembered for good
_photos: dict = {}


def is_verified(uid: str) -> bool:
    if not config.VERIFY_EMAIL or uid in _verified:
        return True
    with db.engine.connect() as c:
        ok = bool(c.execute(sa.select(db.email_ok.c.user_id).where(db.email_ok.c.user_id == uid)).first())
    if ok:
        _verified.add(uid)
    return ok


def mark_verified(uid: str):
    with db.engine.begin() as c:
        if not c.execute(sa.select(db.email_ok.c.user_id).where(db.email_ok.c.user_id == uid)).first():
            c.execute(db.email_ok.insert().values(user_id=uid, verified_at=time.time()))


def _make_link(uid: str, purpose: str, ttl: int) -> str:
    token = secrets.token_urlsafe(32)
    with db.engine.begin() as c:
        # one live link per purpose: a new email makes the older link stop working
        c.execute(db.email_tokens.delete().where(db.email_tokens.c.user_id == uid, db.email_tokens.c.purpose == purpose))
        c.execute(db.email_tokens.delete().where(db.email_tokens.c.expires_at < time.time() - 86400))
        c.execute(db.email_tokens.insert().values(token_hash=_h(token), user_id=uid, purpose=purpose,
                                                  expires_at=time.time() + ttl))
    return token


def _use_link(token: str, purpose: str) -> str:
    """The account a link belongs to. Each link works once and only until it expires."""
    if not token or len(token) > 200:
        raise AuthError("That link isn't valid.")
    with db.engine.begin() as c:
        row = c.execute(sa.select(db.email_tokens).where(db.email_tokens.c.token_hash == _h(token),
                                                          db.email_tokens.c.purpose == purpose)).first()
        if not row or row.used_at:
            raise AuthError("That link has already been used or isn't valid. Ask for a new one.")
        if row.expires_at < time.time():
            raise AuthError("That link has expired. Ask for a new one.")
        c.execute(db.email_tokens.update().where(db.email_tokens.c.token_hash == row.token_hash).values(used_at=time.time()))
    return row.user_id


def send_verify(u) -> bool:
    from . import mailer
    link = f"{config.PUBLIC_URL}/auth/verify?t={_make_link(u.id, 'verify', 3 * 86400)}"
    return mailer.send(u.email, "Confirm your email for Clip Cut", "Confirm your email",
                       "Thanks for joining Clip Cut. Confirm this is your email address to start clipping.",
                       "Confirm my email", link, "The link works for 3 days. If you didn't sign up, you can ignore this email.")


def verify_link(token: str) -> str:
    uid = _use_link(token, "verify")
    mark_verified(uid)
    return uid


def forgot(email: str):
    """Email a reset link if the account exists. Says nothing either way, so this can't be used to find accounts."""
    from . import mailer
    with db.engine.connect() as c:
        u = c.execute(sa.select(db.users).where(db.users.c.email == email.strip().lower())).first()
    if not u or u.disabled:
        return
    link = f"{config.PUBLIC_URL}/reset?t={_make_link(u.id, 'reset', 3600)}"
    mailer.send(u.email, "Reset your Clip Cut password", "Reset your password",
                "Someone asked to reset the password for this Clip Cut account. If that was you, choose a new one below.",
                "Choose a new password", link, "The link works for one hour. If you didn't ask for this, ignore this email and your password stays the same.")


def reset_password(token: str, new: str):
    _check_password_rules(new)
    uid = _use_link(token, "reset")
    with db.engine.begin() as c:
        c.execute(db.users.update().where(db.users.c.id == uid).values(password_hash=hash_password(new)))
        c.execute(db.sessions.delete().where(db.sessions.c.user_id == uid))   # sign out everywhere
    forget(uid)
    mark_verified(uid)          # they proved they can read that inbox
    return get_user(uid)


def get_user(uid: str):
    with db.engine.connect() as c:
        return c.execute(sa.select(db.users).where(db.users.c.id == uid)).first()


def user_ids() -> list:
    with db.engine.connect() as c:
        return [r[0] for r in c.execute(sa.select(db.users.c.id).where(db.users.c.disabled == sa.false()))]


def _create(email: str, name: str, password_hash=None, google_sub=None, strict: bool = False,
            whatsapp: str = "", country: str = "", purpose: str = "", source: str = "",
            signup_ip: str = "", signup_agent: str = ""):
    email = validate_real_email(email, strict=strict and not google_sub)
    name = re.sub(r"\s+", " ", str(name or "").strip())[:120]
    if strict and not google_sub and len(name) < 2:
        raise AuthError("Enter your name.")
    whatsapp = clean_whatsapp(whatsapp, required=strict and not google_sub)
    country = clean_country(country, required=strict and not google_sub)
    purpose = clean_purpose(purpose, required=strict and not google_sub)
    source = re.sub(r"\s+", " ", str(source or "").strip())[:200]
    uid = "u_" + secrets.token_hex(8)
    with db.engine.begin() as c:
        if c.execute(sa.select(db.users.c.id).where(db.users.c.email == email)).first():
            raise AuthError("There is already an account with that email. Sign in instead.")
        if strict and not google_sub:
            canon = _canonical_email(email)
            if canon.endswith("@gmail.com"):
                gmail_rows = c.execute(sa.select(db.users.c.email).where(
                    sa.or_(db.users.c.email.like("%@gmail.com"), db.users.c.email.like("%@googlemail.com")))).all()
                if any(_canonical_email(r[0]) == canon for r in gmail_rows):
                    raise AuthError("There is already an account with that email. Sign in instead.")
            if whatsapp and c.execute(sa.select(db.user_profiles.c.user_id).where(db.user_profiles.c.whatsapp == whatsapp)).first():
                raise AuthError("This WhatsApp number is already registered. Sign in to your existing account.")
        first = c.execute(sa.select(sa.func.count()).select_from(db.users)).scalar() == 0
        # Every new account is a normal user. Admins are made by hand on the server: python -m studio.admin grant <email>
        c.execute(db.users.insert().values(id=uid, email=email, name=name, password_hash=password_hash,
                                           google_sub=google_sub, is_admin=False, created_at=time.time()))
    save_profile(uid, whatsapp=whatsapp, country=country, purpose=purpose, source=source,
                 signup_ip=signup_ip, signup_agent=signup_agent)
    config.user_dir(uid).mkdir(parents=True, exist_ok=True)
    if google_sub:
        mark_verified(uid)      # Google has already confirmed this address
    return get_user(uid), first


def signup(email: str, password: str, name: str = "", whatsapp: str = "", country: str = "",
           purpose: str = "", source: str = "", signup_ip: str = "", signup_agent: str = "",
           strict: bool | None = None):
    """A new account with an email and password. Only a salted scrypt hash of the password is kept."""
    _check_password_rules(password)
    enforced = config.STRICT_SIGNUP if strict is None else strict
    return _create(email, name, password_hash=hash_password(password), strict=enforced,
                   whatsapp=whatsapp, country=country, purpose=purpose, source=source,
                   signup_ip=signup_ip, signup_agent=signup_agent)


def login(email: str, password: str):
    email = email.strip().lower()
    with db.engine.connect() as c:
        u = c.execute(sa.select(db.users).where(db.users.c.email == email)).first()
    if u and not u.password_hash and u.google_sub and not u.disabled:
        raise AuthError("This account uses Google. Choose Continue with Google, or use Forgot password to add a password.")
    if not u or not u.password_hash:
        verify_password(password, _DUMMY)            # same timing whether or not the email exists
        raise AuthError("That email and password don't match.")
    if not verify_password(password, u.password_hash):
        raise AuthError("That email and password don't match.")
    if u.disabled:
        raise AuthError("This account has been disabled.")
    return get_user(u.id)


def change_password(uid: str, current: str, new: str, keep_token: str = ""):
    u = get_user(uid)
    _check_password_rules(new)
    if u.password_hash:
        try:
            login(u.email, current)
        except AuthError:
            raise AuthError("Your current password is not right.")
    with db.engine.begin() as c:
        c.execute(db.users.update().where(db.users.c.id == uid).values(password_hash=hash_password(new)))
        # sign out everywhere else, so a stolen session dies with the old password
        c.execute(db.sessions.delete().where(db.sessions.c.user_id == uid, db.sessions.c.token_hash != _h(keep_token)))
    forget(uid)


# ---------------------------------------------------------------- no sign-in: one built-in owner
LOCAL_ID = "u_local"
_local = None


def local_user():
    """With accounts switched off there is nothing to sign in to: everything belongs to one owner, who may do
    everything. If accounts were used here before, the oldest one becomes the owner, so nothing they made is lost."""
    global _local
    if _local is None:
        with db.engine.begin() as c:
            u = c.execute(sa.select(db.users).order_by(db.users.c.created_at).limit(1)).first()
            if not u:
                c.execute(db.users.insert().values(id=LOCAL_ID, email="you@localhost", name="You", is_admin=True, created_at=time.time()))
            elif not u.is_admin or u.disabled:
                c.execute(db.users.update().where(db.users.c.id == u.id).values(is_admin=True, disabled=False))
            uid = u.id if u else LOCAL_ID
        config.user_dir(uid).mkdir(parents=True, exist_ok=True)
        mark_verified(uid)
        _local = get_user(uid)
    return _local


# ---------------------------------------------------------------- sessions
def _h(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def start_session(uid: str, ip: str = "", agent: str = "") -> str:
    token = secrets.token_urlsafe(32)
    with db.engine.begin() as c:
        c.execute(db.sessions.insert().values(token_hash=_h(token), user_id=uid, created_at=time.time(),
                                              expires_at=time.time() + config.SESSION_DAYS * 86400,
                                              ip=ip[:64], agent=agent[:300]))
        c.execute(db.sessions.delete().where(db.sessions.c.expires_at < time.time()))
    return token


_sess: dict = {}        # session -> (looked up at, user): saves a database round trip on almost every request
SESS_FOR = 20           # seconds; anything about permissions (the admin area) always asks the database instead


def user_for(token: str, fresh: bool = False):
    """The signed-in user for a session cookie, or None."""
    if not token or len(token) > 200:
        return None
    h, now = _h(token), time.time()
    got = None if fresh else _sess.get(h)
    if got and now - got[0] < SESS_FOR:
        return got[1]
    with db.engine.connect() as c:
        row = c.execute(sa.select(db.users).join(db.sessions, db.sessions.c.user_id == db.users.c.id).where(
            db.sessions.c.token_hash == h, db.sessions.c.expires_at > now,
            db.users.c.disabled == sa.false())).first()
    if row:
        if len(_sess) > 50000:
            for k in [k for k, v in list(_sess.items()) if now - v[0] > SESS_FOR]:
                _sess.pop(k, None)
        _sess[h] = (now, row)
    else:
        _sess.pop(h, None)
    return row


def forget(uid: str):
    """This account's sessions changed (signed out, disabled, new password): stop trusting what is remembered."""
    for k in [k for k, v in list(_sess.items()) if v[1].id == uid]:
        _sess.pop(k, None)


def seen_recently(uid: str) -> bool:
    return time.time() - _seen.get(uid, 0) < 300


_seen: dict = {}


def touch(uid: str):
    """Remember when this account was last active, at most once every five minutes."""
    now = time.time()
    if now - _seen.get(uid, 0) < 300:
        return
    _seen[uid] = now
    try:
        with db.engine.begin() as c:
            c.execute(db.users.update().where(db.users.c.id == uid).values(last_seen=now))
    except Exception:  # noqa: BLE001 - never fail a request over this
        pass


def end_session(token: str):
    _sess.pop(_h(token), None)
    with db.engine.begin() as c:
        c.execute(db.sessions.delete().where(db.sessions.c.token_hash == _h(token)))


def cookie_args(token: str) -> dict:
    return {"key": COOKIE, "value": token, "max_age": config.SESSION_DAYS * 86400, "httponly": True,
            "samesite": "lax", "secure": config.SECURE_COOKIES, "path": "/"}


def _device_secret() -> bytes:
    global _dev_key
    if _dev_key is not None:
        return _dev_key
    key_file = config.DATA_DIR / ".device_key"
    with _lock:
        if _dev_key is not None:
            return _dev_key
        try:
            raw = key_file.read_text(encoding="utf-8").strip()
            if len(raw) >= 32:
                _dev_key = raw.encode("utf-8")
                return _dev_key
        except OSError:
            pass
        val = secrets.token_hex(32)
        try:
            key_file.write_text(val, encoding="utf-8")
        except OSError:
            pass
        _dev_key = val.encode("utf-8")
    return _dev_key


def sign_device(uid: str) -> str:
    sig = hmac.new(_device_secret(), uid.encode("utf-8"), hashlib.sha256).hexdigest()[:32]
    return f"{uid}.{sig}"


def has_device_signup(cookie_val: str) -> bool:
    if not cookie_val or "." not in cookie_val or len(cookie_val) > 100:
        return False
    uid, sig = cookie_val.split(".", 1)
    if not re.fullmatch(r"u_[0-9a-f]{16}", uid):
        return False
    expected = hmac.new(_device_secret(), uid.encode("utf-8"), hashlib.sha256).hexdigest()[:32]
    return hmac.compare_digest(sig, expected)


def device_cookie_args(uid: str) -> dict:
    return {"key": DEVICE_COOKIE, "value": sign_device(uid), "max_age": 365 * 86400, "httponly": True,
            "samesite": "lax", "secure": config.SECURE_COOKIES, "path": "/"}


def ip_signup_count(ip: str) -> int:
    ip = str(ip or "").strip()[:64]
    if not ip:
        return 0
    with db.engine.connect() as c:
        return int(c.execute(sa.select(sa.func.count()).select_from(db.user_profiles)
                             .where(db.user_profiles.c.signup_ip == ip)).scalar() or 0)


def check_signup_allowed(ip: str, device_cookie: str = ""):
    limit = config.MAX_SIGNUPS_PER_IP
    if limit <= 0:
        return
    if has_device_signup(device_cookie):
        raise SignupLimitError("An account has already been created on this device. Sign in to your existing account.")
    if ip and ip_signup_count(ip) >= limit:
        raise SignupLimitError("Only one account is allowed per IP address. Already signed up? Sign in instead.")


# ---------------------------------------------------------------- Sign in with Google
def google_ready() -> bool:
    return all(config.google_client())


def google_url(next_path: str = "/app") -> tuple:
    """(address to send the browser to, the one-time state to remember in that browser's cookie)."""
    cid, _ = config.google_client()
    state = secrets.token_urlsafe(24)
    with _lock:
        for k in [k for k, v in _states.items() if v[0] < time.time() - 900]:
            _states.pop(k, None)
        if len(_states) > 5000:               # someone hammering the start link: drop the oldest half
            for k in sorted(_states, key=lambda k: _states[k][0])[:2500]:
                _states.pop(k, None)
        next_path = next_path[:200]
        _states[state] = (time.time(), next_path if re.fullmatch(r"/(?![/\\])[^\\\t\r\n]*", next_path) else "/app")
    return "https://accounts.google.com/o/oauth2/v2/auth?" + urlencode({
        "client_id": cid, "redirect_uri": config.PUBLIC_URL + "/auth/google/callback", "response_type": "code",
        "scope": "openid email profile", "state": state, "prompt": "select_account"}), state


def google_finish(code: str, state: str, signup_ip: str = "", signup_agent: str = "", device_cookie: str = ""):
    """Returns (user, is_first_user, next path)."""
    with _lock:
        st = _states.pop(state, None)
    if not st:
        raise AuthError("That sign-in link has expired. Try again.")
    cid, secret = config.google_client()
    tok = httpx.post("https://oauth2.googleapis.com/token", timeout=30, data={
        "code": code, "client_id": cid, "client_secret": secret, "grant_type": "authorization_code",
        "redirect_uri": config.PUBLIC_URL + "/auth/google/callback"})
    if tok.status_code != 200:
        raise AuthError("Google sign-in failed. Try again.")
    info = httpx.get("https://openidconnect.googleapis.com/v1/userinfo", timeout=30,
                     headers={"Authorization": f"Bearer {tok.json()['access_token']}"}).json()
    if not info.get("email") or not info.get("email_verified") or not info.get("sub"):
        raise AuthError("Google did not confirm that email address.")
    email = info["email"].lower()
    pic = info.get("picture") or ""
    with db.engine.begin() as c:
        # The Google identity (sub) is what proves who someone is. The email is only a way to find an older
        # password account, and only when that account has not been linked to a different Google identity already.
        u = c.execute(sa.select(db.users).where(db.users.c.google_sub == info["sub"])).first()
        if not u:
            u = c.execute(sa.select(db.users).where(db.users.c.email == email)).first()
            if u and u.google_sub and u.google_sub != info["sub"]:
                raise AuthError("This email address is already linked to a different Google account.")
        if u and not u.google_sub:
            # First Google sign-in for an email that already has a password account. That password was set without
            # proving ownership of the email, so drop it (and any open sessions): only the Google owner keeps access.
            c.execute(db.users.update().where(db.users.c.id == u.id).values(google_sub=info["sub"], password_hash=None))
            c.execute(db.sessions.delete().where(db.sessions.c.user_id == u.id))
    if u:
        forget(u.id)
        if u.disabled:
            raise AuthError("This account has been disabled.")
        mark_verified(u.id)
        save_photo(u.id, pic)
        return get_user(u.id), False, st[1]
    check_signup_allowed(signup_ip, device_cookie)
    u, first = _create(email, info.get("name") or "", google_sub=info["sub"],
                       signup_ip=signup_ip, signup_agent=signup_agent)
    save_photo(u.id, pic)
    return u, first, st[1]


PHOTO_TYPES = {b"\xff\xd8\xff": "image/jpeg", b"\x89PNG": "image/png", b"RIFF": "image/webp"}


def save_photo(uid: str, url: str):
    """Keep a copy of the Google profile photo, so the app can show it from its own address. Best effort."""
    from urllib.parse import urlparse
    try:
        host = urlparse(url).hostname or ""
        if not url.startswith("https://") or not (host == "googleusercontent.com" or host.endswith(".googleusercontent.com")):
            return
        url = url.split("=s")[0] + "=s128-c" if "=s" in url else url + "=s128-c"   # a small square version
        r = httpx.get(url, timeout=10, follow_redirects=True)
        data = r.content[:400_001]
        if r.status_code != 200 or len(data) > 400_000 or not any(data.startswith(m) for m in PHOTO_TYPES):
            return
        (config.user_dir(uid) / "photo.img").write_bytes(data)
        _photos.pop(uid, None)
    except Exception:  # noqa: BLE001
        pass


def photo(uid: str):
    """(path, media type) of the saved profile photo, or None. Looked at on disk at most every two minutes."""
    got = _photos.get(uid)
    if got and time.time() - got[0] < 120:
        return got[1]
    f = config.user_dir(uid) / "photo.img"
    out = None
    if f.is_file():
        with f.open("rb") as fh:
            head = fh.read(4)
        kind = next((t for m, t in PHOTO_TYPES.items() if head.startswith(m)), None)
        out = (f, kind) if kind else None
    _photos[uid] = (time.time(), out)
    return out
