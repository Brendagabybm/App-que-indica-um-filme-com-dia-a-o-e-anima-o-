import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty
from kivy.core.window import Window

Window.size = (400, 600)

# Dicionário com listas de filmes por gênero
filmes = {
    'Ação': [
        ('Esquadrão Suicida', 2016),
        ('John Wick', 2014),
        ('The Batman', 2022)
    ],
    'Comédia': [
        ('Minha vida em Marte', 2018),
        ('As Branquelas', 2004),
        ('Os farofeiros', 2018)
    ],
    'Animação': [
        ('Toy Story', 1995),
        ('UP: altas aventuras', 2000),
        ('WALL-E', 2008)
    ]
}


class SugestaoFilmeWidget(BoxLayout):
    mensagem = StringProperty('')

    def sugerir_filme(self):
        nome = self.ids.nome_input.text.strip()  # Remove espaços extras

        if not nome:
            self.mensagem = "Por favor, digite seu nome."
            return

        # Verifica qual botão do grupo está pressionado
        genero_escolhido = ''
        for botao in self.ids.genero_group.children:
            if botao.state == 'down':
                genero_escolhido = botao.text
                break

        if not genero_escolhido:
            self.mensagem = "Por favor, selecione um gênero."
            return

        # Sorteia um filme do gênero
        filme, ano = random.choice(filmes[genero_escolhido])
        self.mensagem = f"Olá, {nome}! Sua sugestão de filme de {genero_escolhido} é: {filme} ({ano})."

    def limpar(self):
        self.ids.nome_input.text = ''
        for botao in self.ids.genero_group.children:
            botao.state = 'normal'
        self.mensagem = ''


class SugestaoFilmeApp(App):
    def build(self):
        return SugestaoFilmeWidget()


if __name__ == '__main__':
    SugestaoFilmeApp().run()
