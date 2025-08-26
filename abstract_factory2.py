from abc import ABC, abstractmethod

class Button(ABC):
    @abstractmethod
    def render(self):
        pass

class Dialog(ABC):
    @abstractmethod
    def render(self):
        pass

class WindowsButton(Button):
    def render(self):
        print("Renderizando botón estilo Windows")

class MacOSButton(Button):
    def render(self):
        print("Renderizando botón estilo MacOS")

class WindowsDialog(Dialog):
    def render(self):
        print("Renderizando diálogo estilo Windows")

class MacOSDialog(Dialog):
    def render(self):
        print("Renderizando diálogo estilo MacOS")

class UIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        pass

    @abstractmethod
    def create_dialog(self) -> Dialog:
        pass

class WindowsUIFactory(UIFactory):
    def create_button(self) -> Button:
        return WindowsButton()

    def create_dialog(self) -> Dialog:
        return WindowsDialog()

class MacOSUIFactory(UIFactory):
    def create_button(self) -> Button:
        return MacOSButton()

    def create_dialog(self) -> Dialog:
        return MacOSDialog()

# Uso de la fábrica
os_type = "Windows"

if os_type == "Windows":
    factory = WindowsUIFactory()
elif os_type == "MacOS":
    factory = MacOSUIFactory()
else:
    raise ValueError("Sistema operativo desconocido")

button = factory.create_button()
dialog = factory.create_dialog()

button.render()
dialog.render()
