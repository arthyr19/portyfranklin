



import ast
import operator
import tkinter as tk


OPERADORES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calcular(expressao: str) -> float:
    """Avalia uma expressão matemática de forma segura."""

    def avaliar(no):
        if isinstance(no, ast.Constant) and isinstance(no.value, (int, float)):
            return no.value
        if isinstance(no, ast.BinOp) and type(no.op) in OPERADORES:
            return OPERADORES[type(no.op)](avaliar(no.left), avaliar(no.right))
        if isinstance(no, ast.UnaryOp) and type(no.op) in OPERADORES:
            return OPERADORES[type(no.op)](avaliar(no.operand))
        raise ValueError("Expressão inválida")

    return avaliar(ast.parse(expressao, mode="eval").body)


class Calculadora:
    BOTOES = [
        ["C", "⌫", "%", "/"],
        ["7", "8", "9", "*"],
        ["4", "5", "6", "-"],
        ["1", "2", "3", "+"],
        ["±", "0", ".", "="],
    ]

    COR_FUNDO = "#1e1e2e"
    COR_TELA = "#2a2a3c"
    COR_NUMERO = "#3a3a50"
    COR_OPERADOR = "#ff9f0a"
    COR_FUNCAO = "#5a5a72"
    COR_TEXTO = "#ffffff"

    def __init__(self, janela: tk.Tk):
        self.janela = janela
        self.janela.title("Calculadora")
        self.janela.configure(bg=self.COR_FUNDO, padx=10, pady=10)
        self.janela.resizable(False, False)

        self.expressao = ""
        self.texto = tk.StringVar(value="0")

        tela = tk.Label(
            janela,
            textvariable=self.texto,
            anchor="e",
            font=("Segoe UI", 28),
            bg=self.COR_TELA,
            fg=self.COR_TEXTO,
            padx=15,
            pady=20,
            width=12,
        )
        tela.grid(row=0, column=0, columnspan=4, sticky="nsew", pady=(0, 10))

        for i, linha in enumerate(self.BOTOES, start=1):
            for j, simbolo in enumerate(linha):
                self._criar_botao(simbolo, i, j)

        janela.bind("<Key>", self._teclado)

    def _criar_botao(self, simbolo: str, linha: int, coluna: int):
        if simbolo in "+-*/=":
            cor = self.COR_OPERADOR
        elif simbolo in ("C", "⌫", "%", "±"):
            cor = self.COR_FUNCAO
        else:
            cor = self.COR_NUMERO

        botao = tk.Button(
            self.janela,
            text=simbolo,
            font=("Segoe UI", 18),
            bg=cor,
            fg=self.COR_TEXTO,
            activebackground=self.COR_TELA,
            activeforeground=self.COR_TEXTO,
            relief="flat",
            width=4,
            height=1,
            command=lambda s=simbolo: self.clicar(s),
        )
        botao.grid(row=linha, column=coluna, padx=4, pady=4, sticky="nsew")

    def clicar(self, simbolo: str):
        if simbolo == "C":
            self.expressao = ""
        elif simbolo == "⌫":
            self.expressao = self.expressao[:-1]
        elif simbolo == "=":
            self._resultado()
            return
        elif simbolo == "±":
            if self.expressao:
                self.expressao = (
                    self.expressao[1:] if self.expressao.startswith("-")
                    else "-" + self.expressao
                )
        else:
            # Evita dois operadores seguidos (ex.: "5++")
            if simbolo in "+-*/%" and self.expressao[-1:] in "+-*/%" and self.expressao:
                self.expressao = self.expressao[:-1]
            self.expressao += simbolo

        self.texto.set(self.expressao or "0")

    def _resultado(self):
        if not self.expressao:
            return
        try:
            valor = calcular(self.expressao)
            if isinstance(valor, float) and valor.is_integer():
                valor = int(valor)
            elif isinstance(valor, float):
                valor = round(valor, 10)
            self.expressao = str(valor)
            self.texto.set(self.expressao)
        except ZeroDivisionError:
            self.expressao = ""
            self.texto.set("Erro: ÷ 0")
        except Exception:
            self.expressao = ""
            self.texto.set("Erro")

    def _teclado(self, evento):
        tecla = evento.char
        if tecla in "0123456789.+-*/%":
            self.clicar(tecla)
        elif evento.keysym in ("Return", "KP_Enter") or tecla == "=":
            self.clicar("=")
        elif evento.keysym == "BackSpace":
            self.clicar("⌫")
        elif evento.keysym == "Escape":
            self.clicar("C")


if __name__ == "__main__":
    raiz = tk.Tk()
    Calculadora(raiz)
    raiz.mainloop()
