# Linux Lab Scripts

Колекція Bash-скриптів для лабораторних робіт
з курсу "Системне програмування та адміністрування ОС".

## Вміст:
 `count_files.sh` - скрипт для підрахунку файлів
 `count-files.conf` — файл конфігурації.
 `count_files.1` — сторінка довідки.
 `packaging/rpm/` — файли для створення RPM-пакета.
 `packaging/deb/` — файли для створення DEB-пакета.
 `.github/workflows/` — автоматизація збірки пакетів через GitHub Actions

## Використання

```bash
./count_files.sh DIRECTORY
```
## Автоматична збірка
GitHub Actions автоматично створює RPM та DEB пакети при push, pull request або вручну.
## Автор
Лазаренко Анна
Студент групи ПІ-242
