from view import CalculatorView, CalculatorController
import customtkinter as ctk

if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    view = CalculatorView()
    controller = CalculatorController(view)
    view.set_controller(controller)
    view.mainloop()