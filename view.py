import customtkinter as ctk

class CalculatorView(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.configure(fg_color=("#FFFFFF", "#F5F5F5"))
        self.controller = None
        self.buttons = {}
        self.base_buttons = {}

        self.title("简易计算器")
        self.geometry("340x520")
        self.resizable(False, False)

        self.mode_segment = ctk.CTkSegmentedButton(
            self,
            values=["标准模式", "程序员", "时间"],
            command=self.on_mode_segment_click
        )
        self.mode_segment.pack(pady=(10, 5))
        self.mode_segment.set("标准模式")

        self.display_frame = ctk.CTkFrame(self, fg_color=("#FFFFFF", "#FFFFFF"))
        self.display_frame.pack(padx=20, pady=(10, 10), fill="x")

        self.entry = ctk.CTkEntry(
            self.display_frame,
            height=60,
            font=("Inter", 36, "bold"),
            text_color=("#5A189A", "#4A148C"),
            fg_color=("#FFFFFF", "#FFFFFF"),
            justify="right"
        )
        self.entry.pack(fill="x", padx=10, pady=10)
        self.entry.insert(0, "0")

        self.sub_label = ctk.CTkLabel(
            self.display_frame,
            text="",
            font=("Inter", 12),
            text_color=("#8A2BE2", "#7B1FA2")
        )
        self.sub_label.pack(anchor="e", padx=5)

        self.base_frame = ctk.CTkFrame(self.display_frame, fg_color="transparent")
        self._setup_base_buttons()

        self.button_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.button_frame.pack(padx=20, pady=10, fill="both", expand=True)

        self.setup_standard_buttons()

    def set_controller(self, controller):
        self.controller = controller

    def on_mode_segment_click(self, value):
        if self.controller:
            self.controller.handle_mode_change(value)

    def update_display(self, main_text, sub_text=None):
        self.entry.delete(0, "end")
        self.entry.insert(0, main_text)
        if sub_text is not None:
            self.sub_label.configure(text=sub_text)

    def get_display_text(self):
        return self.entry.get()

    def resize_window(self, width, height):
        self.geometry(f"{width}x{height}")

    def clear_button_frame(self):
        for widget in self.button_frame.winfo_children():
            widget.destroy()
        self.buttons = {}

    def _setup_base_buttons(self):
        bases = ["HEX", "DEC", "OCT", "BIN"]
        for base in bases:
            btn = ctk.CTkButton(
                self.base_frame,
                text=base,
                height=24,
                font=("Inter", 12, "bold"),
                anchor="w",
                fg_color="transparent",
                text_color=("gray20", "gray80"),
                hover_color=("#dfe4ea", "#2f3542"),
                command=lambda b=base: self.controller.handle_base_change(b) if self.controller else None
            )
            btn.pack(fill="x", pady=1)
            self.base_buttons[base] = btn

    def update_base_selection(self, active_base):
        colors = {
            "active": ("#48dbfb", "#0984e3"),
            "inactive": "transparent"
        }
        text_colors = {
            "active": "white",
            "inactive": ("gray20", "gray80")
        }
        for base, btn in self.base_buttons.items():
            if base == active_base:
                btn.configure(fg_color=colors["active"], text_color=text_colors["active"])
            else:
                btn.configure(fg_color=colors["inactive"], text_color=text_colors["inactive"])

    def set_base_frame_visibility(self, visible):
        if visible:
            self.base_frame.pack(fill="x", pady=(5, 0))
        else:
            self.base_frame.pack_forget()

    def update_button_states(self, base):
        hex_chars = "ABCDEF"
        digits = "0123456789"
        valid_chars = ""
        if base == "HEX":
            valid_chars = digits + hex_chars
        elif base == "DEC":
            valid_chars = digits
        elif base == "OCT":
            valid_chars = "01234567"
        elif base == "BIN":
            valid_chars = "01"

        for char, btn in self.buttons.items():
            if char in hex_chars + digits:
                state = "normal" if char in valid_chars else "disabled"
                btn.configure(state=state)
            if char == ".":
                btn.configure(state="disabled")

    def setup_standard_buttons(self):
        self.set_base_frame_visibility(False)
        self.clear_button_frame()
        buttons = [
            ('CLEAR', 0, 0, "danger"), ('Backspace', 0, 1, "action", 2), ('/', 0, 3, "action"),
            ('7', 1, 0, "normal"), ('8', 1, 1, "normal"), ('9', 1, 2, "normal"), ('*', 1, 3, "action"),
            ('4', 2, 0, "normal"), ('5', 2, 1, "normal"), ('6', 2, 2, "normal"), ('-', 2, 3, "action"),
            ('1', 3, 0, "normal"), ('2', 3, 1, "normal"), ('3', 3, 2, "normal"), ('+', 3, 3, "action"),
            ('0', 4, 0, "normal", 2), ('.', 4, 2, "normal"), ('=', 4, 3, "success")
        ]
        self._create_grid(buttons, cols=4)

    def setup_programmer_buttons(self):
        self.set_base_frame_visibility(True)
        self.clear_button_frame()
        self.resize_window(400, 520)
        buttons = [
            ("A", 0, 0, "hex", 1), ("<<", 0, 1, "action"), (">>", 0, 2, "action"),
            ("CLEAR", 0, 3, "danger"), ("Backspace", 0, 4, "action"),
            ("B", 1, 0, "hex", 1), ("(", 1, 1, "normal"), (")", 1, 2, "normal"),
            ("%", 1, 3, "action"), ("÷", 1, 4, "action"),
            ("C", 2, 0, "hex", 1), ("7", 2, 1, "normal"), ("8", 2, 2, "normal"),
            ("9", 2, 3, "normal"), ("×", 2, 4, "action"),
            ("D", 3, 0, "hex", 1), ("4", 3, 1, "normal"), ("5", 3, 2, "normal"),
            ("6", 3, 3, "normal"), ("−", 3, 4, "action"),
            ("E", 4, 0, "hex", 1), ("1", 4, 1, "normal"), ("2", 4, 2, "normal"),
            ("3", 4, 3, "normal"), ("+", 4, 4, "action"),
            ("F", 5, 0, "hex", 1), ("+/-", 5, 1, "action"), ("0", 5, 2, "normal"),
            (".", 5, 3, "normal"), ("=", 5, 4, "success"),
        ]
        self._create_grid(buttons, cols=5)

    def setup_time_buttons(self):
        self.set_base_frame_visibility(False)
        self.clear_button_frame()
        self.resize_window(340, 520)
        buttons = [
            ('CLEAR', 0, 0, "danger"), ('Backspace', 0, 1, "action", 2), ('=', 0, 3, "success"),
            ('1', 1, 0, "normal"), ('2', 1, 1, "normal"), ('3', 1, 2, "normal"), ('h', 1, 3, "time"),
            ('4', 2, 0, "normal"), ('5', 2, 1, "normal"), ('6', 2, 2, "normal"), ('m', 2, 3, "time"),
            ('7', 3, 0, "normal"), ('8', 3, 1, "normal"), ('9', 3, 2, "normal"), ('+', 3, 3, "action"),  # 加按钮
            ('0', 4, 0, "normal", 2), ('.', 4, 2, "normal"), ('-', 4, 3, "action")  # 减按钮
        ]
        self._create_grid(buttons, cols=4)

    def _create_grid(self, buttons, cols):
        rows = max((btn[1] for btn in buttons), default=-1) + 1
        for i in range(cols):
            self.button_frame.grid_columnconfigure(i, weight=1)
        for i in range(rows):
            self.button_frame.grid_rowconfigure(i, weight=1)

        for btn_data in buttons:
            text = btn_data[0]
            row = btn_data[1]
            col = btn_data[2]
            style = btn_data[3]
            colspan = btn_data[4] if len(btn_data) > 4 else 1
            state = btn_data[5] if len(btn_data) > 5 else "normal"
            self.create_button(text, row, col, colspan, style, state)

    # ↓↓↓ 关键！这行前面必须是 4 个空格，和上面的 def _create_grid 对齐 ↓↓↓
    def create_button(self, text, row, col, colspan, style, state="normal"):
        colors = {
            "danger": ("#B3D9FF", "#80BDFF"),
            "action": ("#B2F0E0", "#80E0C8"),
            "normal": ("#F8F0F5", "#FDF2F8"),
            "hex": ("#E0F7FF", "#B3E0FF"),
            "time": ("#E0FFE0", "#B3FFB3"),
            "info": ("#FFE8E8", "#FFCCCC"),
            "success": ("#E8DAF5", "#D4BDE9")
        }
        display_text = "C" if text == "CLEAR" else "⌫" if text == "Backspace" else text

        btn = ctk.CTkButton(
            self.button_frame,
            text=display_text,
            corner_radius=8,
            font=("Inter", 18, "bold"),
            fg_color=colors.get(style, colors["normal"]),
            text_color={
                "danger": ("#1E6F9F", "#2A7FAA"),
                "action": ("#000000", "#000000"),
                "normal": ("#C94C8C", "#D96A9C"),
                "hex": ("#0F6292", "#1E88E5"),
                "time": ("#2E7D32", "#388E3C"),
                "info": ("#C62828", "#D32F2F"),
                "success": ("#5A189A", "#4A148C")
            }.get(style, ("#C94C8C", "#D96A9C")),
            state=state,
            command=lambda t=text: self.controller.handle_button_click(t) if self.controller else None
        )
        btn.grid(row=row, column=col, columnspan=colspan, padx=3, pady=3, sticky="nsew")
        self.buttons[text] = btn

class CalculatorController:
    def __init__(self, view):
        self.view = view
        self.current_mode = "标准模式"
        self.current_base = "DEC"

    def handle_mode_change(self, mode):
        self.current_mode = mode
        if mode == "程序员":
            self.view.setup_programmer_buttons()
            self.view.update_base_selection(self.current_base)
            self.view.update_button_states(self.current_base)
        elif mode == "标准模式":
            self.view.setup_standard_buttons()
        elif mode == "时间":
            self.view.setup_time_buttons()

    def handle_base_change(self, base):
        self.current_base = base
        self.view.update_base_selection(base)
        self.view.update_button_states(base)

    def handle_button_click(self, text):
        current_text = self.view.get_display_text()
        if text == "CLEAR":
            self.view.update_display("0", "")
        elif text == "Backspace":
            new_text = current_text[:-1] if len(current_text) > 1 else "0"
            self.view.update_display(new_text)
        elif text == "=":
            try:
                # 把显示的乘除符号替换成 Python 能识别的符号
                expr = current_text.replace("×", "*").replace("÷", "/").replace("−", "-")
                # 识别时间表达式，比如 "1h30m+2h15m"
                import re
                time_parts = re.findall(r'(\d+h\d*m|\d+h|\d+m)', expr)
                for part in time_parts:
                    total_min = self._parse_time(part)
                    expr = expr.replace(part, str(total_min))
                # 计算结果（结果单位是分钟）
                result_min = eval(expr)
                # 转成 h:m 格式
                h = int(result_min // 60)
                m = int(result_min % 60)
                result_str = f"{h}h{m}m" if h > 0 else f"{m}m"
                self.view.update_display(result_str, current_text + "=")
            except Exception as e:
                self.view.update_display("错误", current_text + "=")
        elif text in ["h", "m"]:
            # 直接追加 h/m 标记
            self.view.update_display(current_text + text)
        else:
            if current_text == "0" and text not in "+-*/=().":
                self.view.update_display(text)
            else:
                self.view.update_display(current_text + text)

    def _parse_time(self, s):
        """解析时间字符串，返回总分钟数，例如 "1h30m" → 90"""
        total = 0
        current = ""
        for c in s:
            if c.isdigit():
                current += c
            elif c == "h":
                total += int(current) * 60
                current = ""
            elif c == "m":
                total += int(current)
                current = ""
        return total