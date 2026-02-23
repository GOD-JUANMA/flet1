import flet as ft

def main(page: ft.Page):
    page.title = "Manejo de estilos en flet"
    page.window.min_width = 900
    page.window.min_height = 600

    # Estilos
    estilo_1 = ft.TextStyle(bgcolor="#f6e7af", color="#2856b3", weight=ft.FontWeight.BOLD, size=28)
    estilo_2 = ft.TextStyle(color=ft.Colors.PURPLE, size=35, italic=True)
    estilo_3 = ft.TextStyle(bgcolor=ft.Colors.BLACK, color=ft.Colors.LIME, size=40)

    # Componentes de texto
    texto1 = ft.Text("Arriba", style=estilo_1)
    texto2 = ft.Text("Medio", style=estilo_2)
    texto3 = ft.Text("Abajo", style=estilo_3)

    page.add(texto1, texto2, texto3)

if __name__ == "__main__":
    ft.app(target=main)