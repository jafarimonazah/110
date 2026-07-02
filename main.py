from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.core.text import LabelBase
import arabic_reshaper
from bidi.algorithm import get_display

# =============================================
# 1. تابع اصلاح متن فارسی (راست‌چین و اتصال حروف)
def fa(text):
    reshaped_text = arabic_reshaper.reshape(text)  # اتصال حروف
    bidi_text = get_display(reshaped_text)         # راست‌چین کردن
    return bidi_text
# =============================================

# 2. ثبت فونت B Mitra
# فایل B Mitra.ttf باید کنار این فایل باشد
LabelBase.register(name="BMitra", fn_regular="B Mitra.ttf")

# تنظیم اندازه پنجره (برای تست در ویندوز)
Window.size = (400, 600)

class PhoneApp(App):
    def build(self):
        # تغییر نام برنامه در نوار عنوان (Title Bar)
        self.title = "رمزياب تيان"
        
        self.font_name = "BMitra"

        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        # عنوان برنامه در داخل کادر (بالای صفحه) - رمزینه
        title = Label(
            text=fa('رمزینه'), 
            font_size=24, 
            size_hint_y=None, 
            height=50,
            font_name=self.font_name
        )
        layout.add_widget(title)

        # راهنما
        layout.add_widget(Label(
            text=fa('شماره تماس خود را وارد کنید:'), 
            font_size=16, 
            size_hint_y=None, 
            height=30,
            font_name=self.font_name
        ))

        # ورودی شماره تماس (فقط اعداد)
        self.phone_input = TextInput(
            hint_text=fa('شماره تماس'), 
            input_filter='int', 
            multiline=False, 
            font_size=18,
            font_name=self.font_name
        )
        layout.add_widget(self.phone_input)

        # دکمه محاسبه (فرمول: (شماره * 7 - 3) و سپس ۵ رقم آخر)
        btn_calc = Button(
            text=fa('تولید رمز'), 
            font_size=18, 
            size_hint_y=None, 
            height=50, 
            background_color=(0.3, 0.7, 0.3, 1),
            font_name=self.font_name
        )
        btn_calc.bind(on_press=self.calculate_phone)
        layout.add_widget(btn_calc)

        # کادر دکمه‌ای نمایش نتیجه
        self.result_label = Label(
            text=fa('رمز تولید شده: 0'),
            font_size=20,
            size_hint_y=None,
            height=60,
            bold=True,
            color=(0, 0.5, 0, 1),
            font_name=self.font_name
        )
        layout.add_widget(self.result_label)

        # دکمه خروج
        btn_exit = Button(
            text=fa('خروج'), 
            font_size=16, 
            size_hint_y=None, 
            height=40, 
            background_color=(0.8, 0.2, 0.2, 1),
            font_name=self.font_name
        )
        btn_exit.bind(on_press=self.stop)
        layout.add_widget(btn_exit)

        return layout

    def calculate_phone(self, instance):
        try:
            phone = int(self.phone_input.text)
            # فرمول: (شماره تماس * 7) - 3
            full_result = (phone * 7) - 3
            # گرفتن ۵ رقم آخر با باقیمانده بر ۱۰۰۰۰۰
            last_five_digits = full_result % 100000
            self.result_label.text = fa(f'رمز تولید شده: {last_five_digits}')
            self.result_label.color = (0, 0.5, 0, 1)  # سبز
        except ValueError:
            self.result_label.text = fa('خطا: لطفاً فقط عدد وارد کنید!')
            self.result_label.color = (1, 0, 0, 1)  # قرمز

if __name__ == '__main__':
    PhoneApp().run()
