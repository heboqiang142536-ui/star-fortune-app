from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button
from kivy.uix.label import Label
import random

star_list = ["白羊座","金牛座","双子座","巨蟹座","狮子座","处女座",
             "天秤座","天蝎座","射手座","摩羯座","水瓶座","双鱼座"]

fortune_dict = {
    "白羊座":["适合主动出击，大胆表达想法","财运尚可，不要冲动消费","今天适合运动释放精力"],
    "金牛座":["适合宅下来休息","做事稳一点，别急着做决定","适合整理物品"],
    "双子座":["沟通运势很好，适合交朋友","容易分心，专注一件事","消息会比较多"],
    "巨蟹座":["情绪敏感，多照顾自己感受","适合陪伴家人朋友","不要想太多内耗"],
    "狮子座":["适合展示自己，自信一点","贵人运不错","注意不要太强势"],
    "处女座":["适合规划、整理、学习","容易纠结细节，放宽心","小事慢慢来"],
    "天秤座":["适合社交、约会","选择困难，别反复纠结","审美在线"],
    "天蝎座":["适合独处思考","隐藏的机会出现","情绪不要积压"],
    "射手座":["适合出门、散心","学习效率高","不要盲目乐观"],
    "摩羯座":["适合踏实干活，稳步推进","压力偏大，记得休息","适合长期规划"],
    "水瓶座":["脑洞很多，适合创新","想法容易不被理解","保持独立"],
    "双鱼座":["灵感很强，适合创作","容易情绪化，分清现实和想象","温柔待人"]
}
color_list = ["红色","橙色","黄色","绿色","青色","蓝色","紫色","粉色"]

class FortuneLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = 20
        self.spacing = 15

        self.spinner = Spinner(
            text="选择星座",
            values=star_list,
            size_hint=(1, 0.15)
        )
        self.spinner.bind(text=self.on_select_star)

        self.fortune_label = Label(text="今日运势：\n请先选择星座", size_hint=(1,0.4))
        self.color_label = Label(text="幸运色：", size_hint=(1,0.15))
        self.num_label = Label(text="幸运数字：", size_hint=(1,0.15))

        self.btn = Button(text="换一卦", size_hint=(1,0.15))
        self.btn.bind(on_press=self.refresh)

        self.add_widget(self.spinner)
        self.add_widget(self.fortune_label)
        self.add_widget(self.color_label)
        self.add_widget(self.num_label)
        self.add_widget(self.btn)

        self.now_star = ""

    def on_select_star(self, spinner, text):
        self.now_star = text
        self.refresh(None)

    def refresh(self, instance):
        if not self.now_star:
            return
        fu = random.choice(fortune_dict[self.now_star])
        c = random.choice(color_list)
        n = random.randint(1,10)
        self.fortune_label.text = f"今日运势：\n{fu}"
        self.color_label.text = f"幸运色：{c}"
        self.num_label.text = f"幸运数字：{n}"

class StarFortuneApp(App):
    def build(self):
        return FortuneLayout()

if __name__ == "__main__":
    StarFortuneApp().run()
