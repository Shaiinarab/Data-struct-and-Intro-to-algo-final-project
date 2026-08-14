
# Queue & Stack Simulation

## English Version

### Overview
This project is a modular Python application designed to demonstrate the practical use of **Queue (FIFO)** and **Stack (LIFO)** data structures through real-world simulations.  
It is implemented using Object-Oriented Programming (OOP) principles and includes both **Command-Line Interface (CLI)** and **Graphical User Interface (GUI)**.

The goal of the project is to clearly show how abstract data structures can be applied to real scenarios such as printer job management and browser navigation.

---

### Simulated Systems

#### 1. Print Queue Manager (Queue – FIFO)
- Submits print jobs with filename and page count
- Processes jobs in the order they were received
- Handles empty queue conditions with custom exceptions

#### 2. Browser Back Simulator (Stack – LIFO)
- Opens web pages with optional titles
- Navigates backward through browsing history
- Prevents invalid back operations when no previous page exists

---

### Project Structure

```

.
├── main.py                # CLI entry point
├── gui.py                 # Tkinter GUI
├── queue_system.py        # Queue and print manager logic
├── stack_system.py        # Stack and browser logic
├── models.py              # Immutable data models
├── errors.py              # Custom exceptions
├── utils/
│   ├── parsing.py         # Command parsing and validation
│   └── time.py            # Time utilities
├── tests/
│   ├── conftest.py
│   ├── test_queue_system.py
│   └── test_stack_system.py

````

---

### Design Principles
- Separation of concerns
- Single responsibility per module
- Explicit and domain-specific error handling
- Immutable data models using dataclasses
- Testable and extensible architecture

---

### How to Run

#### Command-Line Interface
```bash
python main.py
````

#### Graphical User Interface

```bash
python gui.py
```

---

### Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* Tkinter
* Pytest
* Dataclasses
* collections.deque

---

## نسخه فارسی

### معرفی پروژه

این پروژه یک برنامه پایتونی ماژولار است که برای نمایش کاربرد عملی **ساختمان داده‌های صف (Queue)** و **پشته (Stack)** طراحی شده است.
پیاده‌سازی پروژه بر اساس اصول **برنامه‌نویسی شی‌گرا (OOP)** انجام شده و شامل دو رابط **خط فرمان (CLI)** و **رابط گرافیکی (GUI)** می‌باشد.

هدف پروژه نشان دادن نحوه استفاده از مفاهیم انتزاعی ساختمان داده‌ها در مسائل واقعی مانند مدیریت صف چاپ و دکمه بازگشت مرورگر است.

---

### سیستم‌های شبیه‌سازی‌شده

#### ۱. مدیریت صف چاپ (Queue – FIFO)

* ثبت فایل‌های چاپی با نام و تعداد صفحات
* پردازش درخواست‌ها به ترتیب ورود
* مدیریت حالت صف خالی با خطاهای اختصاصی

#### ۲. شبیه‌ساز دکمه Back مرورگر (Stack – LIFO)

* باز کردن صفحات با عنوان اختیاری
* بازگشت به صفحات قبلی به ترتیب صحیح
* جلوگیری از بازگشت غیرمجاز در صورت نبود صفحه قبلی

---

### اصول طراحی

* تفکیک مسئولیت‌ها
* ماژول‌های کوچک و قابل نگهداری
* مدیریت شفاف خطاها
* استفاده از مدل‌های داده‌ای غیرقابل تغییر
* قابلیت تست و توسعه‌پذیری بالا

---

### نحوه اجرا

#### حالت خط فرمان

```bash
python main.py
```

#### رابط گرافیکی

```bash
python gui.py
```

---

### فناوری‌های استفاده‌شده

* Python
* برنامه‌نویسی شی‌گرا
* Tkinter
* Pytest
* Dataclasses

---

### Academic Note

This project was developed as a **final term project for the Data Structures course**.

این پروژه به‌عنوان **پروژه پایان‌ترم درس ساختمان داده** تهیه و پیاده‌سازی شده است.
