import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class BlackjackApp(App):
    def build(self):
        self.balance = 100
        self.bet = 10

        self.layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=10
        )

        self.info = Label(
            text="Игра в 21 очко",
            font_size=28
        )
        self.layout.add_widget(self.info)

        self.balance_label = Label(
            text="Монеты: 100",
            font_size=22
        )
        self.layout.add_widget(self.balance_label)

        self.cards_label = Label(
            text="Нажми Начать",
            font_size=24
        )
        self.layout.add_widget(self.cards_label)

        self.start_button = Button(
            text="Начать игру (ставка 10)",
            font_size=22
        )
        self.start_button.bind(on_release=self.start_game)
        self.layout.add_widget(self.start_button)

        self.hit_button = Button(
            text="Взять карту",
            font_size=22,
            disabled=True
        )
        self.hit_button.bind(on_release=self.hit)
        self.layout.add_widget(self.hit_button)

        self.stand_button = Button(
            text="Остановиться",
            font_size=22,
            disabled=True
        )
        self.stand_button.bind(on_release=self.stand)
        self.layout.add_widget(self.stand_button)

        self.reset_button = Button(
            text="Сбросить монеты",
            font_size=22
        )
        self.reset_button.bind(on_release=self.reset)
        self.layout.add_widget(self.reset_button)

        return self.layout

    def start_game(self, instance):
        if self.balance < self.bet:
            self.info.text = "Недостаточно монет!"
            return

        self.balance -= self.bet
        self.player = [random.randint(2, 11),
                       random.randint(2, 11)]
        self.dealer = [random.randint(2, 11),
                       random.randint(2, 11)]

        self.hit_button.disabled = False
        self.stand_button.disabled = False
        self.start_button.disabled = True

        self.update_screen()

        if sum(self.player) == 21:
            self.stand(instance)

    def hit(self, instance):
        self.player.append(random.randint(2, 11))

        if sum(self.player) > 21:
            self.info.text = "Перебор! Ты проиграл."
            self.finish()
        else:
            self.update_screen()

    def stand(self, instance):
        while sum(self.dealer) < 17:
            self.dealer.append(random.randint(2, 11))

        player_score = sum(self.player)
        dealer_score = sum(self.dealer)

        if dealer_score > 21 or player_score > dealer_score:
            self.balance += self.bet * 2
            self.info.text = "Ты выиграл!"
        elif player_score == dealer_score:
            self.balance += self.bet
            self.info.text = "Ничья!"
        else:
            self.info.text = "Ты проиграл!"

        self.finish()

    def update_screen(self):
        self.cards_label.text = (
            f"Твои карты: {self.player}\n"
            f"Очки: {sum(self.player)}\n\n"
            f"Карты дилера: {self.dealer[0]}, ?"
        )

        self.balance_label.text = f"Монеты: {self.balance}"

    def finish(self):
        self.cards_label.text = (
            f"Твои очки: {sum(self.player)}\n"
            f"Очки дилера: {sum(self.dealer)}"
        )

        self.balance_label.text = f"Монеты: {self.balance}"

        self.hit_button.disabled = True
        self.stand_button.disabled = True
        self.start_button.disabled = False

    def reset(self, instance):
        self.balance = 100
        self.balance_label.text = "Монеты: 100"
        self.info.text = "Игра в 21 очко"
        self.cards_label.text = "Нажми Начать"


BlackjackApp().run()