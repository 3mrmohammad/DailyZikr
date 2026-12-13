from utils.validators import is_valid_email, is_valid_password
from utils.security import hash_password, verify_password
from repositories import user_repository


def register(email, password):
    email = (email or "").strip().lower()
    password = password or ""

    if not email or not password:
        return {"success": False, "message": "البريد وكلمة المرور مطلوبين"}

    if not is_valid_email(email):
        return {"success": False, "message": "صيغة البريد غير صحيحة"}

    if not is_valid_password(password):
        return {"success": False, "message": "كلمة المرور لازم تكون 6 حروف على الأقل"}

    if user_repository.get_user_by_email(email) is not None:
        return {"success": False, "message": "البريد ده مستخدم بالفعل"}

    password_hash = hash_password(password)
    user_id = user_repository.create_user(email, password_hash)

    return {"success": True, "message": "تم إنشاء الحساب بنجاح", "user_id": user_id}


def login(email, password):
    email = (email or "").strip().lower()
    password = password or ""

    if not email or not password:
        return {"success": False, "message": "البريد وكلمة المرور مطلوبين"}

    user = user_repository.get_user_by_email(email)

    if user is None or not verify_password(password, user["password_hash"]):
        return {"success": False, "message": "البريد أو كلمة المرور غلط"}

    return {
        "success": True,
        "message": "تم تسجيل الدخول",
        "user": {"id": user["id"], "email": user["email"]}
    }
