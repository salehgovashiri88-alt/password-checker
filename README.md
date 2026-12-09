# Password Checker | ارزیاب گذرواژه

A small command-line learning project that estimates password guessability locally with zxcvbn. It does not save the entered password or send it to a service.

یک پروژهٔ آموزشی کوچک برای خط فرمان که میزان حدس‌پذیری گذرواژه را با zxcvbn روی همان دستگاه تخمین می‌زند. گذرواژه ذخیره نمی‌شود و به سرویسی ارسال نمی‌شود.

> **Privacy | حریم خصوصی:** The program asks for input with Python's hidden-input prompt. Use a sample password, never a password you currently use. Avoid typing secrets into shared or recorded terminals.
>
> برنامه گذرواژه را با ورودی مخفی دریافت می‌کند. از یک نمونه استفاده کن، نه گذرواژه‌ای که اکنون برای حسابی به کار می‌بری. اطلاعات محرمانه را در ترمینال اشتراکی یا ضبط‌شده وارد نکن.

## Requirements | پیش‌نیازها

- Python 3.10 or newer
- Python نسخهٔ 3.10 یا جدیدتر

## Install and run | نصب و اجرا

```bash
python -m pip install -r requirements.txt
python password_checker.py
```

On Windows, use `py` instead of `python` if needed. | در Windows، در صورت نیاز به‌جای `python` از `py` استفاده کن.

## Tests | آزمون‌ها

```bash
python -m unittest -v
```

## What the result means | معنی نتیجه

zxcvbn compares patterns against common words and known password-guessing strategies. Its 0–4 score is an estimate, not a guarantee that a password is safe or unsafe. This project does not check whether an account has been breached and does not replace a password manager or multi-factor authentication.

zxcvbn الگوها را با واژه‌های رایج و روش‌های شناخته‌شدهٔ حدس‌زدن گذرواژه مقایسه می‌کند. امتیاز ۰ تا ۴ فقط یک تخمین است و ایمن یا ناایمن بودن گذرواژه را تضمین نمی‌کند. این پروژه بررسی نمی‌کند که حسابی در رخداد افشای اطلاعات بوده یا نه و جایگزین password manager یا احراز هویت چندمرحله‌ای نیست.

## Learning goals | هدف‌های یادگیری

This project practices Python modules, dependency management, hidden terminal input, test writing, and privacy-aware handling of sensitive input.

این پروژه تمرینی برای ماژول‌های Python، مدیریت وابستگی، ورودی مخفی ترمینال، نوشتن آزمون و نگهداری آگاهانه از اطلاعات حساس است.
