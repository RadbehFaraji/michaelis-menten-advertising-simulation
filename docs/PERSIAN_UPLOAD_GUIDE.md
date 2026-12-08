# راهنمای انتشار مخزن و دریافت DOI

این بسته آماده بارگذاری است، اما DOI فقط پس از انتشار واقعی در Zenodo ایجاد می‌شود.

## بخش اول: بارگذاری در GitHub

1. وارد حساب خود در https://github.com شوید.
2. از علامت `+` بالا، گزینه `New repository` را انتخاب کنید.
3. نام مخزن را دقیقاً این بگذارید:
   `michaelis-menten-advertising-simulation`
4. توضیح پیشنهادی:
   `Synthetic Michaelis–Menten dataset and reproducible code for advertising budget allocation research.`
5. گزینه `Public` را انتخاب کنید.
6. گزینه‌های افزودن README، .gitignore و License را فعال نکنید؛ این بسته فایل‌های خودش را دارد و مجوز هنوز باید توسط شما انتخاب شود.
7. `Create repository` را بزنید.
8. فایل ZIP را از حالت فشرده خارج کنید. وارد پوشه‌ای شوید که فایل README.md در ریشه آن قرار دارد.
9. در صفحه مخزن GitHub روی `Add file` و سپس `Upload files` کلیک کنید.
10. تمام فایل‌ها و پوشه‌های داخل بسته را انتخاب و بارگذاری کنید (خود فایل ZIP را به‌جای محتویات آن بارگذاری نکنید).
11. پایین صفحه، پیام commit بنویسید:
    `Add dataset, documentation, and reproducible generation code`
12. روی `Commit changes` کلیک کنید.

## بخش دوم: اتصال GitHub به Zenodo

1. وارد https://zenodo.org شوید و حساب بسازید یا وارد شوید.
2. از گزینه ورود با GitHub استفاده کنید و مجوز اتصال Zenodo را تأیید کنید.
3. در Zenodo از منوی پروفایل، بخش GitHub را باز کنید.
4. `Sync now` را بزنید.
5. مخزن `michaelis-menten-advertising-simulation` را پیدا کنید و کلید آن را روشن کنید.
6. مطمئن شوید مخزن فعال/Enabled شده است.

مستند رسمی: https://help.zenodo.org/docs/github/enable-repository/

## بخش سوم: ساخت Release در GitHub

این مرحله را فقط پس از فعال کردن مخزن در Zenodo انجام دهید.

1. به صفحه مخزن GitHub برگردید.
2. وارد بخش `Releases` شوید و `Create a new release` را انتخاب کنید.
3. برای tag گزینه `v1.0.0` را وارد و ایجاد کنید.
4. عنوان Release را بگذارید:
   `v1.0.0 — Initial dataset release`
5. در توضیحات بنویسید:
   `Initial release of the synthetic Michaelis–Menten advertising budget allocation dataset, workbook, documentation, and reproducible Python generator.`
6. روی `Publish release` کلیک کنید.

پس از این کار Zenodo باید Release را آرشیو کند و رکورد DOI بسازد. در Zenodo بررسی کنید که رکورد درست ایجاد شده و اطلاعات آن صحیح است.

راهنمای رسمی GitHub: https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content

## بخش چهارم: تکمیل اطلاعات Zenodo

در رکورد ایجادشده، اطلاعات نویسنده و سایر metadata را بازبینی کنید. نام نویسنده باید دقیقاً مطابق نامی باشد که می‌خواهید در مقاله و استناد علمی بیاید. ORCID را در صورت داشتن اضافه کنید.

- Resource type: Dataset
- Title: Simulated Michaelis–Menten Dataset for Advertising Budget Allocation
- Version: 1.0.0
- Keywords: Michaelis–Menten; synthetic data; simulation; advertising budget allocation; nonlinear regression
- Description: متن فایل `zenodo_metadata_template.md` را استفاده کنید.
- License: خودتان مجوز را آگاهانه انتخاب کنید. Zenodo به‌طور پیش‌فرض CC BY 4.0 را پیشنهاد می‌کند، اما این انتخاب را بدون بررسی مالکیت و شرایط پروژه تأیید نکنید.

## بخش پنجم: استفاده از DOI در مقاله

پس از انتشار، DOI به شکل `10.xxxx/zenodo.xxxxxxx` خواهد بود. DOI را از صفحه رکورد Zenodo کپی کنید؛ از حدس زدن یا استفاده از DOI رزروشده/منتشرنشده خودداری کنید.

برای مقاله می‌توانید در بخش Data Availability از این الگو استفاده کنید:

`The synthetic dataset and the code used to generate it are publicly available at Zenodo: https://doi.org/DOI`

عبارت `DOI` را با شناسه واقعی جایگزین کنید. چون داده‌ها مصنوعی هستند، در مقاله نیز آن‌ها را synthetic/simulated data معرفی کنید.

## نکته مهم درباره تغییرات بعدی

برای اصلاح داده‌ها بعد از انتشار، فایل نسخه منتشرشده را بی‌صدا جایگزین نکنید. یک نسخه جدید GitHub Release (مثلاً `v1.1.0`) ایجاد کنید تا Zenodo نسخه جدید را آرشیو کند. DOI نسخه مشخص و DOI مفهومی/همه نسخه‌ها را از صفحه Zenodo بررسی کنید.
