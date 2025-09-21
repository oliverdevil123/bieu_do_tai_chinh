from kivymd.uix.banner.banner import OneLineListItem

from kivymd.uix.screen import MDScreen
from kivymd.uix.menu import MDDropdownMenu
from kivy_garden.matplotlib.backend_kivyagg import FigureCanvasKivyAgg
import matplotlib.pyplot as plt
import yfinance as yf
TICKER_MAP ={
    "GC=F": "Giá vàng quốc tế",
    "BTC-USD": "Bitcoin",
    "AAPL": "Apple (cổ phiếu)",
    "USDVND=X": "tỷ giá USD/VNĐ",
} # muốn đặt thêm mã thì thêm và theo đúng code ví dụ MSFT,...
class DetailScreen(MDScreen):
    def open_menu(self):
        periods = ["1d", "5d", "1mo", "6mo","1y"]
        menu_items = [
            {
                "text": p,
                "viewclass": "OneLineListItem",
                "on_release": lambda x=p: self.set_period(x),
            } for p in periods
        ]
        self.menu = MDDropdownMenu(
            caller=self.ids.period_btn,
            items = menu_items,
            width_mult=3,
        )
        self.menu.open()
    def set_period(self, value):
        self.ids.period_btn.text =value
        self.menu.dismiss()
    def load_chart(self):
        ticker = self.ids.ticker_input.text.strip()
        period = self.ids.period_btn.text.strip()
        self.ids.chart_box.clear_widgets()
        try:
            data = yf.download(ticker, period=period,interval="1d")
            if data.empty:
                self.ids.desc_label.text = "Không tìm thấy dữ liệu!"
                return
            desc = TICKER_MAP.get(ticker, f"Biểu đồ:{ticker}")
            dates = data.index.strftime("%Y-%m-%d")
            prices = data["Close"]
            fig, ax = plt.subplots()
            ax.plot(dates,prices,marker = "o", color = "gold")
            ax.set_title(desc)
            ax.set_xlabel("Ngày")
            ax.set_ylabel("Giá")
            plt.xticks(rotation = 45, fontsize=8)
            chart = FigureCanvasKivyAgg(fig)
            self.ids.chart_box.add_widget(chart)
        except Exception as e:
            self.ids.desc_label.text = f"lỗi: {str(e)}"
