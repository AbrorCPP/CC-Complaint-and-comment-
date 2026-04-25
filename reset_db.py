import os
import glob
import subprocess

# 1. Eski bazani o'chirish
if os.path.exists('db.sqlite3'):
    os.remove('db.sqlite3')
    print("✅ db.sqlite3 o'chirildi")

# 2. Migratsiya fayllarini o'chirish
for app in ['accounts', 'clinics', 'reviews']:
    migration_files = glob.glob(f'{app}/migrations/000*.py')
    for f in migration_files:
        os.remove(f)
        print(f"✅ {f} o'chirildi")

# 3. Yangi migratsiya yaratish va yozish
print("⏳ Migratsiyalar tayyorlanmoqda...")
subprocess.run(['python', 'manage.py', 'makemigrations', 'accounts', 'clinics', 'reviews'])
subprocess.run(['python', 'manage.py', 'migrate'])

print("🎉 Baza to'liq yangilandi! Endi 'python manage.py createsuperuser' ni ishga tushiring.")
