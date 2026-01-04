#!/usr/bin/env python3
"""
Instagram Cookie Extractor for Firefox
=====================================
تمام کوکی‌های اینستاگرام را از فایرفاکس استخراج می‌کند و در فرمت‌های مختلف ذخیره می‌کند

کوکی‌هایی که استخراج می‌شود:
- sessionid, ds_user_id, csrftoken, mid
- ig_did, datr, wd, rur
"""

import json
import os
from typing import Dict, Optional

import browsercookie


def extract_all_instagram_cookies() -> Optional[Dict[str, str]]:
    """
    تمام کوکی‌های اینستاگرام را از فایرفاکس می‌گیرد

    Returns:
        Dict: {cookie_name: cookie_value} یا None در صورت خطا
    """
    try:
        # دریافت تمام کوکی‌ها از فایرفاکس
        cj = browsercookie.firefox()

        # لیست تمام کوکی‌هایی که می‌خواهیم
        target_cookies = {
            'sessionid': None,
            'ds_user_id': None,
            'csrftoken': None,
            'mid': None,
            'ig_did': None,
            'datr': None,
            'wd': None,
            'rur': None
        }

        # جستجو در کوکی‌ها
        for cookie in cj:
            if 'instagram' in cookie.domain:
                cookie_name = cookie.name.lower()
                if cookie_name in target_cookies:
                    target_cookies[cookie.name] = cookie.value

        # حذف موارد None (کوکی‌های پیدانشده)
        found_cookies = {k: v for k, v in target_cookies.items() if v is not None}

        if not found_cookies:
            print("❌ هیچ کوکی اینستاگرامی پیدا نشد")
            print("🔍 مطمئن شوید که در فایرفاکس به instagram.com لاگین کرده‌اید")
            return None

        return found_cookies

    except Exception as e:
        print(f"❌ خطا در استخراج کوکی‌ها: {e}")
        return None


def save_cookies_json(cookies: Dict[str, str], filename: str = "instagram_cookies.json"):
    """ذخیره کوکی‌ها در فایل JSON"""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(cookies, f, indent=2, ensure_ascii=False)
    print(f"✅ کوکی‌ها در {filename} ذخیره شدند")


def save_cookies_env(cookies: Dict[str, str], filename: str = ".env"):
    """ذخیره کوکی‌ها در فایل .env برای instacomments"""
    # کوکی‌های مورد نیاز instacomments
    required_for_instacomments = ['sessionid', 'ds_user_id', 'csrftoken', 'mid']

    env_content = "# Instagram Cookies - Auto-generated\n"

    for cookie_name in required_for_instacomments:
        if cookie_name in cookies:
            # تبدیل به فرمت env (UPPER_CASE)
            env_key = cookie_name.upper().replace('DS_USER_ID', 'DS_USER_ID')
            env_content += f'{env_key}="{cookies[cookie_name]}"\n'

    # ذخیره فایل .env
    with open(filename, "w", encoding="utf-8") as f:
        f.write(env_content)

    print(f"✅ فایل {filename} برای instacomments ساخته شد")


def save_all_cookies_env(cookies: Dict[str, str], filename: str = ".env.all"):
    """ذخیره تمام کوکی‌ها در فایل .env"""
    env_content = "# All Instagram Cookies - Auto-generated\n"

    for cookie_name, cookie_value in cookies.items():
        env_key = cookie_name.upper().replace('DS_USER_ID', 'DS_USER_ID')
        env_content += f'{env_key}="{cookie_value}"\n'

    with open(filename, "w", encoding="utf-8") as f:
        f.write(env_content)

    print(f"✅ تمام کوکی‌ها در {filename} ذخیره شدند")


def print_cookie_summary(cookies: Dict[str, str]):
    """نمایش خلاصه کوکی‌ها"""
    print("\n" + "=" * 50)
    print("📊 خلاصه کوکی‌های اینستاگرام")
    print("=" * 50)

    # کوکی‌های مهم برای instacomments
    important = ['sessionid', 'ds_user_id', 'csrftoken', 'mid']
    for cookie in important:
        status = "✅" if cookie in cookies else "❌"
        print(f"{status} {cookie:15} : {cookies.get(cookie, 'NOT FOUND')[:30]}...")

    # سایر کوکی‌ها
    others = ['ig_did', 'datr', 'wd', 'rur']
    print("\n📌 سایر کوکی‌ها:")
    for cookie in others:
        status = "✅" if cookie in cookies else "❌"
        print(f"{status} {cookie:15} : {cookies.get(cookie, 'NOT FOUND')[:30]}...")


def main():
    """اجرای اصلی"""
    print("🔍 در حال استخراج کوکی‌های اینستاگرام از فایرفاکس...")

    cookies = extract_all_instagram_cookies()

    if not cookies:
        return

    # نمایش خلاصه
    print_cookie_summary(cookies)

    # ذخیره در فرمت‌های مختلف
    print("\n💾 در حال ذخیره کوکی‌ها...")
    save_cookies_json(cookies)
    save_cookies_env(cookies)  # فایل .env برای instacomments
    save_all_cookies_env(cookies)  # فایل .env.all برای آرشیو

    print("\n✨ تمام!")
    print("\nبرای استفاده از instacomments:")
    print("  cd instacomments")
    print("  cp ../.env .")
    print("  python instacomments.py --url YOUR_URL")


if __name__ == "__main__":
    main()