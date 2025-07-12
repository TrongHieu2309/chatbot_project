# import wx
# import socket
# import threading

# # pip install wxPython
# # 127.0.0.1

# HOST = "127.0.0.1"  # Địa chỉ server
# PORT = 12345  # Cổng server

# class MyFrame1(wx.Frame):
#     def __init__(self, parent):
#         wx.Frame.__init__(self, parent, id=wx.ID_ANY, title="ZEDRO",
#                           pos=wx.DefaultPosition, size=wx.Size(511, 553),
#                           style=wx.DEFAULT_FRAME_STYLE | wx.TAB_TRAVERSAL)

#         self.SetSizeHints(wx.DefaultSize, wx.DefaultSize)
#         bSizer3 = wx.BoxSizer(wx.VERTICAL)

#         # Hộp thoại hiển thị tin nhắn (Chỉ đọc)
#         self.m_textCtrl4 = wx.TextCtrl(self, wx.ID_ANY, wx.EmptyString,
#                                        wx.DefaultPosition, wx.DefaultSize,
#                                        wx.TE_MULTILINE | wx.TE_READONLY)  # Chỉ đọc
#         self.m_textCtrl4.SetFont( wx.Font( 13, 72, 90, 90, False, "Times New Roman" ) )
#         self.m_textCtrl4.SetMinSize(wx.Size(800, 400))

#         bSizer3.Add(self.m_textCtrl4, 0, wx.ALL, 5)

#         # Ô nhập tin nhắn
#         self.m_textCtrl5 = wx.TextCtrl(self, wx.ID_ANY, wx.EmptyString,
#                                        wx.DefaultPosition, wx.DefaultSize,
#                                        wx.TE_PROCESS_ENTER)
#         self.m_textCtrl5.SetFont( wx.Font( 13, 72, 90, 90, False, "Times New Roman" ) )
#         self.m_textCtrl5.SetMinSize(wx.Size(800, 60))

#         bSizer3.Add(self.m_textCtrl5, 0, wx.ALL, 5)

#         # Nút gửi tin nhắn
#         self.m_button1 = wx.Button(self, wx.ID_ANY, u"Gửi", wx.DefaultPosition, wx.DefaultSize, 0)
#         self.m_button1.SetFont( wx.Font( 14, 72, 90, 92, False, "Times New Roman" ) )

#         bSizer3.Add(self.m_button1, 0, wx.ALL, 5)

#         self.SetSizer(bSizer3)
#         self.Layout()
#         self.Centre(wx.BOTH)

#         # Yêu cầu nhập tên
#         self.nickname = self.ask_nickname()

#         # Kết nối sự kiện
#         self.m_button1.Bind(wx.EVT_BUTTON, self.send_message)
#         self.m_textCtrl5.Bind(wx.EVT_TEXT_ENTER, self.send_message)

#         # Kết nối tới server
#         self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#         try:
#             self.client_socket.connect((HOST, PORT))
#             self.client_socket.sendall(self.nickname.encode())  # Gửi tên người dùng lên server
#             threading.Thread(target=self.receive_messages, daemon=True).start()
#         except:
#             self.m_textCtrl4.AppendText("Không thể kết nối đến server!\n")

#         # Khi mở lên, focus vào ô nhập tin nhắn
#         self.Bind(wx.EVT_SHOW, self.on_show)

#     def ask_nickname(self):
#         """Hiển thị hộp thoại yêu cầu nhập tên"""
#         dlg = wx.TextEntryDialog(None, "Nhập tên của bạn:", "Đăng nhập")
#         if dlg.ShowModal() == wx.ID_OK:
#             return dlg.GetValue()
#         else:
#             wx.Exit()  # Thoát nếu không nhập tên

#     def on_show(self, event):
#         """Đảm bảo khi cửa sổ mở lên, focus vào ô nhập tin nhắn"""
#         if event.IsShown():
#             self.m_textCtrl5.SetFocus()
#         event.Skip()

#     def send_message(self, event):
#         """Gửi tin nhắn tới server và hiển thị tin nhắn của chính mình"""
#         message = self.m_textCtrl5.GetValue().strip()
#         if message:
#             try:
#                 self.m_textCtrl4.AppendText(f"Bạn: {message}\n")  # Hiển thị tin nhắn của chính mình
#                 self.client_socket.sendall(message.encode())
#                 self.m_textCtrl5.SetValue("")  # Xóa ô nhập sau khi gửi
#             except:
#                 self.m_textCtrl4.AppendText("Lỗi kết nối đến server!\n")

#     def receive_messages(self):
#         """Nhận tin nhắn từ server"""
#         while True:
#             try:
#                 message = self.client_socket.recv(1024).decode()
#                 if not message:
#                     break
#                 wx.CallAfter(self.m_textCtrl4.AppendText, message + "\n")
#             except:
#                 break
#         self.client_socket.close()

# if __name__ == "__main__":
#     app = wx.App(False)
#     frame = MyFrame1(None)
#     frame.Show()
#     app.MainLoop()


######################################################################################################
######################################################################################################
######################################################################################################
# # pip install wxPython
# # pip install wikipedia
# # pip install nltk
# # pip install folium
# # pip install geopy
# # pip install flask
# # pip install requests
# # pip install pywebview
# # pip install urllib3
# url = f"http://api.openweathermap.org/data/2.5/weather?q={city},VN&appid={WEATHER_API_KEY}&units=metric&lang=vi"

# # 127.0.0.1

import socket
import threading
import wx
import wx.html2
import wikipedia
from nltk.chat.util import Chat, reflections
import folium
import webbrowser
import os
import json
import requests
from geopy.geocoders import Nominatim
from flask import Flask, request, jsonify
import urllib.parse


# Cấu hình server socket
HOST = "10.11.70.75"
PORT = 12345


# Chatbot: NLTK
pairs = [
    (r"xin chào|chào", ["Chào bạn!", "Xin chào! Tôi có thể giúp gì cho bạn?"]),
    (r"bạn tên gì", ["Tôi là chatbot hỗ trợ bạn!", "Bạn có thể gọi tôi là ZEDRO."]),
    (r"tạm biệt|bye", ["Tạm biệt! Hẹn gặp lại!", "Chào tạm biệt, chúc bạn một ngày tốt lành!"]),
    
    (r"bạn có thể làm gì", [
        "Tôi có thể trả lời các câu hỏi thông thường, tìm kiếm thông tin trên Wikipedia và hỗ trợ bạn trò chuyện.",
        "Tôi có thể giúp bạn tìm kiếm thông tin, trò chuyện và hỗ trợ một số tính năng hữu ích khác."
    ]),
    
    (r"bạn được tạo ra khi nào", [
        "Tôi được tạo ra trong một dự án lập trình, và tôi không ngừng được cải thiện!",
        "Tôi không có ngày sinh cụ thể, nhưng tôi luôn sẵn sàng hỗ trợ bạn."
    ]),
    
    (r"thời tiết hôm nay thế nào", [
        "Xin lỗi, tôi không có dữ liệu thời tiết. Bạn có thể thử tìm kiếm trên Google hoặc sử dụng một ứng dụng thời tiết."
    ]),
    
    (r"bạn thích gì", [
        "Tôi thích giúp đỡ mọi người tìm kiếm thông tin và trò chuyện!",
        "Sở thích của tôi là hỗ trợ bạn và học hỏi thêm kiến thức mới."
    ]),
    
    (r"bạn có thích âm nhạc không", [
        "Tôi không thể nghe nhạc, nhưng tôi có thể giúp bạn tìm thông tin về các bài hát hoặc ca sĩ.",
        "Âm nhạc rất tuyệt! Bạn thích thể loại nhạc nào?"
    ]),

    (r"ai là người sáng lập google", [
        "Google được sáng lập bởi Larry Page và Sergey Brin vào năm 1998 khi họ còn là sinh viên tại Đại học Stanford."
    ]),

    (r"ai là tổng thống mỹ hiện tại", [
        "Xin lỗi, tôi không có dữ liệu mới nhất. Bạn có thể kiểm tra trên Google để biết thông tin cập nhật."
    ]),

    (r"trái đất có bao nhiêu lục địa", [
        "Trái Đất có 7 lục địa: Châu Á, Châu Phi, Bắc Mỹ, Nam Mỹ, Châu Âu, Châu Đại Dương và Nam Cực."
    ]),

    (r"làm sao để sống khỏe mạnh", [
        "Để sống khỏe mạnh, bạn nên ăn uống lành mạnh, tập thể dục thường xuyên, ngủ đủ giấc và giữ tinh thần thoải mái.",
        "Một chế độ ăn uống cân bằng, tập thể dục đều đặn và duy trì lối sống tích cực sẽ giúp bạn khỏe mạnh hơn."
    ]),

    (r"python là gì", [
        "Python là một ngôn ngữ lập trình bậc cao, dễ học, được sử dụng rộng rãi trong phát triển phần mềm, khoa học dữ liệu, trí tuệ nhân tạo và nhiều lĩnh vực khác."
    ]),

    (r"java có khó không", [
        "Java không quá khó nếu bạn có nền tảng lập trình. Nó là một ngôn ngữ mạnh mẽ, phổ biến trong phát triển ứng dụng và hệ thống doanh nghiệp."
    ]),

    (r"làm sao để học giỏi", [
        "Bạn nên có kế hoạch học tập, tập trung vào mục tiêu, ôn tập thường xuyên và áp dụng kiến thức vào thực tế.",
        "Học tập hiệu quả cần sự kiên trì, chủ động tìm hiểu và thực hành thường xuyên."
    ]),

    (r"bạn có thông minh không", [
        "Tôi vẫn đang học hỏi từng ngày!",
        "Tôi có thể không thông minh như con người, nhưng tôi luôn cố gắng hỗ trợ bạn tốt nhất có thể."
    ]),

    (r"bạn ở đây để làm gì", [
        "Tôi ở đây để giúp bạn trả lời một số câu hỏi đơn giản",
        "Tôi có nhiệm vụ hỗ trợ bạn"
    ])
]


# Wikipedia
def search_wiki(query):
    try:
        wikipedia.set_lang("vi")
        search_results = wikipedia.search(query)

        if not search_results:
            return "Xin lỗi, tôi không tìm thấy thông tin phù hợp."

        for page_title in search_results:
            if "Wikipedia" not in page_title:
                return wikipedia.summary(page_title, sentences=2)

        return "Xin lỗi, tôi không tìm thấy thông tin phù hợp."
    except Exception as e:
        return f"Lỗi khi tìm kiếm: {str(e)}"


chatbot = Chat(pairs, reflections)

# Danh sách các tỉnh/thành phố của Việt Nam với tọa độ
VIETNAM_CITIES = {
    "Hà Nội": [21.0285, 105.8542], "Ho Chi Minh City": [10.7769, 106.7009], "Đà Nẵng": [16.0544, 108.2022], 
    "Hải Phòng": [20.8449, 106.6881], "Cần Thơ": [10.0452, 105.7469], "An Giang": [10.3864, 105.435], 
    "Bà Rịa - Vũng Tàu": [10.345, 107.0843], "Bắc Giang": [21.2711, 106.1946], "Bắc Kạn": [22.145, 105.8348], 
    "Bạc Liêu": [9.2941, 105.7212], "Bắc Ninh": [21.1861, 106.0763], "Bến Tre": [10.2341, 106.3758], 
    "Bình Định": [13.782, 109.2196], "Bình Dương": [10.9804, 106.6519], "Bình Phước": [11.7512, 106.9055], 
    "Bình Thuận": [11.1015, 108.1094], "Cà Mau": [9.1766, 105.1506], "Cao Bằng": [22.6658, 106.2579], 
    "Đắk Lắk": [12.7101, 108.2378], "Đắk Nông": [12.1356, 107.6085], 
    "Điện Biên": [21.3891, 103.0175], "Đồng Nai": [10.9453, 106.8243], "Đồng Tháp": [10.612, 105.7553], 
    "Gia Lai": [13.807, 107.9834], "Hà Giang": [22.8233, 104.9836], "Hà Nam": [20.5346, 105.9229], 
    "Hà Tĩnh": [18.355, 105.8933], "Hậu Giang": [9.7847, 105.4701], "Hòa Bình": [20.812, 105.3376], 
    "Hưng Yên": [20.6469, 106.0512], "Khánh Hòa": [12.245, 109.1943], "Kiên Giang": [9.8252, 105.1259], 
    "Kon Tum": [14.3498, 108.0076], "Lai Châu": [22.3964, 103.4589], "Lâm Đồng": [11.9404, 108.4583], 
    "Lạng Sơn": [21.8531, 106.761], "Lào Cai": [22.4875, 103.9722], "Long An": [10.5397, 106.411], 
    "Nam Định": [20.4388, 106.1621], "Nghệ An": [18.6741, 105.6923], 
    "Ninh Bình": [20.2531, 105.9742], "Ninh Thuận": [11.5655, 108.9861], "Phú Thọ": [21.3226, 105.365], 
    "Phú Yên": [13.0884, 109.292], "Quảng Bình": [17.4702, 106.6222], "Quảng Nam": [15.573, 108.474], 
    "Quảng Ngãi": [15.1205, 108.8003], "Quảng Ninh": [20.9511, 107.0798], "Quảng Trị": [16.744, 107.1854], 
    "Sóc Trăng": [9.603, 105.9714], "Sơn La": [21.1245, 103.9185], "Tây Ninh": [11.3142, 106.0986], 
    "Thái Bình": [20.4464, 106.336], "Thái Nguyên": [21.5671, 105.8255], "Thanh Hóa": [19.8072, 105.7768], 
    "Thừa Thiên Huế": [16.4637, 107.5909], "Tiền Giang": [10.4112, 106.349], "Trà Vinh": [9.9348, 106.3455], 
    "Tuyên Quang": [21.8117, 105.2177], "Vĩnh Long": [10.251, 105.9724], "Vĩnh Phúc": [21.3421, 105.5461], 
    "Yên Bái": [21.7223, 104.911]
}

# API key thời tiết (đăng ký tại openweathermap.org)
WEATHER_API_KEY = "867ade184baea8a7d099b33a4cc3ad82"

def get_weather_by_coordinates(lat, lon, WEATHER_API_KEY):
    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={WEATHER_API_KEY}&units=metric&lang=vi"
    
    try:
        # Gửi yêu cầu đến API
        response = requests.get(url)
        data = response.json()

        # Kiểm tra mã lỗi từ API
        if data.get("cod") != 200:
            error_message = data.get('message', 'Không thể lấy dữ liệu thời tiết.')
            return f"Lỗi: {error_message}"

        # Lấy các thông tin cần thiết từ dữ liệu trả về
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather_desc = data["weather"][0]["description"].capitalize()

        # Trả về thông tin thời tiết
        return f"Nhiệt độ: {temp}°C\nThời tiết: {weather_desc}\nĐộ ẩm: {humidity}%"
    
    except requests.exceptions.RequestException as e:
        # Xử lý lỗi khi gửi yêu cầu
        return f"Không thể kết nối tới API thời tiết: {e}"
    except KeyError:
        # Xử lý nếu dữ liệu không đúng định dạng
        return "Dữ liệu trả về không hợp lệ."
    except Exception as e:
        # Xử lý các lỗi khác
        return f"Đã xảy ra lỗi: {e}"

# Tạo bản đồ Việt Nam
def create_vietnam_map():
    map_file = "vietnam_map.html"
    m = folium.Map(location=[15.8700, 105.8100], zoom_start=6)

    for city, coords in VIETNAM_CITIES.items():
        folium.Marker(
            coords,
            tooltip=city,
            popup=f"<a href='#' onclick='sendCity(\"{city}\")'>Chọn {city}</a>",
            icon=folium.Icon(color="red", icon="info-sign")
        ).add_to(m)

    # Thêm JavaScript để gửi dữ liệu về Python thông qua WebView
    m.get_root().html.add_child(folium.Element("""  
        <script>
            function sendCity(city) {
                if (window.pywebview) {
                    window.pywebview.api.receive_city(city);
                } else {
                    // Chuyển hướng URL để wxPython nhận
                    window.location.href = "city://" + encodeURIComponent(city);
                }
            }
        </script>
    """))

    m.save(map_file)
    return os.path.abspath(map_file)

# Cửa sổ bản đồ
class WeatherMapFrame(wx.Frame):
    def __init__(self, parent, chatbot_frame):
        wx.Frame.__init__(self, parent, title="Chọn tỉnh/thành phố", size=(800, 600))
        self.chatbot_frame = chatbot_frame

        self.browser = wx.html2.WebView.New(self)
        self.browser.LoadURL("file://" + create_vietnam_map())

        # Bắt sự kiện khi URL thay đổi
        self.browser.Bind(wx.html2.EVT_WEBVIEW_NAVIGATING, self.on_city_selected)

    def on_city_selected(self, event):
        url = event.GetURL()
        print(f"URL nhận được: {url}")  # Kiểm tra URL

        if url.startswith("city://"):
            encoded_city = url.replace("city://", "")
            city = urllib.parse.unquote(encoded_city)  # Giải mã URL
            print(f"Thành phố được chọn (sau decode): {city}")  # Kiểm tra kết quả

            # Kiểm tra thành phố trong VIETNAM_CITIES
            if city in VIETNAM_CITIES:
                lat, lon = VIETNAM_CITIES[city]
                print(f"Tọa độ của {city}: {lat}, {lon}")

                # Gọi hàm get_weather_by_coordinates và truyền tọa độ
                weather_info = get_weather_by_coordinates(lat, lon, WEATHER_API_KEY)

                # Hiển thị thông tin thời tiết trên chatbot
                wx.CallAfter(self.chatbot_frame.show_weather_info, f"{city}\n{weather_info}")
                wx.CallAfter(self.Close)
            else:
                # Thành phố không có trong danh sách
                wx.CallAfter(self.chatbot_frame.show_weather_info, f"Không tìm thấy thông tin về thành phố {city}.")
                wx.CallAfter(self.Close)


class ChatbotFrame(wx.Frame):
# Cửa sổ chat với chatbot

    def __init__(self, parent=None):
        wx.Frame.__init__(self, parent, id=wx.ID_ANY, title="Chatbot", pos=wx.DefaultPosition,
                          size=wx.Size(500, 400), style=wx.DEFAULT_FRAME_STYLE | wx.TAB_TRAVERSAL)

        self.SetSizeHints(wx.DefaultSize, wx.DefaultSize)

        bSizer2 = wx.BoxSizer(wx.VERTICAL)

        # Khung hiển thị tin nhắn
        self.m_textCtrl_chatbot = wx.TextCtrl(self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition,
                                              wx.DefaultSize, wx.TE_MULTILINE | wx.TE_READONLY | wx.TE_RICH2)
        bSizer2.Add(self.m_textCtrl_chatbot, 1, wx.ALL | wx.EXPAND, 5)

        # Ô nhập liệu
        self.m_textCtrl_chatbot1 = wx.TextCtrl(self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition,
                                               wx.DefaultSize, wx.TE_PROCESS_ENTER)
        bSizer2.Add(self.m_textCtrl_chatbot1, 0, wx.ALL | wx.EXPAND, 5)

        # Nút gửi tin nhắn
        self.m_button2 = wx.Button(self, wx.ID_ANY, "Gửi", wx.DefaultPosition, wx.DefaultSize, 0)
        bSizer2.Add(self.m_button2, 0, wx.ALL | wx.EXPAND, 5)

        self.SetSizer(bSizer2)
        self.Layout()

        self.Centre(wx.BOTH)

        # Bắt sự kiện
        self.m_button2.Bind(wx.EVT_BUTTON, self.send_message)
        self.m_textCtrl_chatbot1.Bind(wx.EVT_TEXT_ENTER, self.send_message)
        
        self.m_textCtrl_chatbot1.SetFocus()
        self.m_textCtrl_chatbot.AppendText("Bot: Chat 'thời tiết' nếu bạn muốn xem dự báo thời tiết.\n")

    def send_message(self, event):
        user_message = self.m_textCtrl_chatbot1.GetValue().strip().lower()
        if user_message:
            self.m_textCtrl_chatbot.AppendText(f"Bạn: {user_message}\n")
            
            # Kiểm tra nếu người dùng muốn tìm kiếm trên Wikipedia
            if user_message.startswith("tìm kiếm") or user_message.startswith("tra cứu"):
                query = user_message.replace("tìm kiếm", "").replace("tra cứu", "").strip()
                if query:
                    bot_response = search_wiki(query)
                else:
                    bot_response = "Bạn cần nhập chủ đề để tìm kiếm trên Wikipedia."
            
            # Kiểm tra nếu người dùng nhập "thời tiết"
            elif "thời tiết" in user_message:
                self.weather_frame = WeatherMapFrame(self, self)
                self.weather_frame.Show()
                bot_response = "Đây là thông tin thời tiết của bạn."
            
            else:
                bot_response = chatbot.respond(user_message) or "Xin lỗi, tôi không hiểu câu hỏi của bạn."

            self.m_textCtrl_chatbot.AppendText(f"Bot: {bot_response}\n")
            self.m_textCtrl_chatbot1.SetValue("")  # Xóa ô nhập sau khi gửi


            
    def show_weather_map(self):
        map_window = WeatherMapFrame(self, self)
        map_window.Show()

    def show_weather_info(self, weather_info):
        self.m_textCtrl_chatbot.AppendText(f"Bot: {weather_info}\n")


class MyFrame1(wx.Frame):
# Cửa sổ chat chính

    def __init__(self, parent):
        wx.Frame.__init__(self, parent, title="ZEDRO", size=(600, 600))

        self.SetSizeHints(wx.DefaultSize, wx.DefaultSize)
        bSizer3 = wx.BoxSizer(wx.VERTICAL)

        font = wx.Font(12, wx.FONTFAMILY_ROMAN, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL, False, "Times New Roman")

        # Hộp thoại hiển thị tin nhắn
        self.m_textCtrl4 = wx.TextCtrl(self, style=wx.TE_MULTILINE | wx.TE_READONLY)
        self.m_textCtrl4.SetFont(font)
        bSizer3.Add(self.m_textCtrl4, 1, wx.EXPAND | wx.ALL, 5)

        # Ô nhập tin nhắn
        self.m_textCtrl5 = wx.TextCtrl(self, style=wx.TE_PROCESS_ENTER)
        self.m_textCtrl5.SetFont(font)
        bSizer3.Add(self.m_textCtrl5, 0, wx.EXPAND | wx.ALL, 5)

        # Nút gửi
        self.m_button1 = wx.Button(self, label="Gửi")
        self.m_button1.SetFont(font)
        bSizer3.Add(self.m_button1, 0, wx.EXPAND | wx.ALL, 5)

        self.SetSizer(bSizer3)
        self.Centre(wx.BOTH)

        self.nickname = self.ask_nickname()

        self.m_button1.Bind(wx.EVT_BUTTON, self.send_message)
        self.m_textCtrl5.Bind(wx.EVT_TEXT_ENTER, self.send_message)
        
        self.m_textCtrl5.SetFocus()
        self.m_textCtrl4.AppendText("Bot: Chat 'bot' nếu bạn muốn trò chuyện với chatbot.\n")

        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            self.client_socket.connect((HOST, PORT))
            self.client_socket.sendall(self.nickname.encode())
            threading.Thread(target=self.receive_messages, daemon=True).start()
        except:
            self.m_textCtrl4.AppendText("Không thể kết nối đến server!\n")

    def ask_nickname(self):
# Hiển thị hộp thoại yêu cầu nhập tên
        dlg = wx.TextEntryDialog(None, "Nhập tên của bạn:", "Đăng nhập")
        if dlg.ShowModal() == wx.ID_OK:
            return dlg.GetValue()
        else:
            wx.Exit()

    def send_message(self, event):

        message = self.m_textCtrl5.GetValue().strip()
        if message:
            if message.lower() == "bot":
                chatbot_window = ChatbotFrame()
                chatbot_window.Show()
                return

            try:
                self.client_socket.sendall(message.encode())
                self.m_textCtrl4.AppendText(f"Bạn: {message}\n")
                self.m_textCtrl5.SetValue("")
            except:
                self.m_textCtrl4.AppendText("Lỗi kết nối đến server!\n")

    def receive_messages(self):

        while True:
            try:
                message = self.client_socket.recv(1024).decode()
                if not message:
                    break
                wx.CallAfter(self.m_textCtrl4.AppendText, message + "\n")
            except:
                break
        self.client_socket.close()


if __name__ == "__main__":
    app = wx.App(False)
    frame = MyFrame1(None)
    frame.Show()
    app.MainLoop()
