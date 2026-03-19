import flet as ft
from app.styles.estilos import Buttons, Cards, Colors, Inputs, Textos
from app.components.popup import confirm_dialog

def home_view(page: ft.Page):
    # --- UI Elements ---
    titulo = ft.Text("CARRITO DE COMPRAS", style=Textos.H1)
    
    # Inputs para los datos del producto
    nombre_input = ft.TextField(label="Producto", **Inputs.INPUT_PRIMARY)
    precio_input = ft.TextField(label="Precio Unitario", **Inputs.INPUT_PRIMARY, keyboard_type=ft.KeyboardType.NUMBER)
    cantidad_input = ft.TextField(label="Cantidad", **Inputs.INPUT_PRIMARY, keyboard_type=ft.KeyboardType.NUMBER)

    async def calcular_y_mostrar(e):
        try:
            # Captura de datos y cálculo
            producto = nombre_input.value
            precio = float(precio_input.value)
            cantidad = int(cantidad_input.value)
            total = precio * cantidad

            titulo_modal = "Confirmación de Pedido"
            mensaje_modal = (
                f"Resumen:\n"
                f"• {producto}\n"
                f"• {cantidad} unidad(es) x ${precio:,.2f}\n"
                f"--------------------------\n"
                f"TOTAL: ${total:,.2f}"
            )

            # Mostramos el diálogo de confirmación
            await confirm_dialog(
                page, 
                titulo_modal, 
                mensaje_modal, 
                lambda: print("Venta Registrada"), 
                bgcolor=Colors.BLACK
            )

        except ValueError:
            # Validación simple por si los campos están vacíos o no son números
            print("Error: Revisa que el precio y la cantidad sean números.")

    # Botón de acción
    btn_calcular = ft.ElevatedButton(
        "PROCESAR COMPRA", 
        style=Buttons.BUTTON_PRIMARY, 
        on_click=calcular_y_mostrar
    )

    # Contenedor de los elementos
    columna = ft.Column(
        controls=[
            titulo, 
            nombre_input, 
            precio_input, 
            cantidad_input, 
            btn_calcular
        ],
        spacing=20,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )

    card = ft.Container(content=columna, **Cards.tarjeta)

    # Contenedor principal con el Alignment corregido
    return ft.Container(
        content=card,
        expand=True,
        alignment=ft.Alignment(0, 0) # Solución al error de 'attribute center'
    )