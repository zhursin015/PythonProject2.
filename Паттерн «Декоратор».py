# 1. Жұмыс істеп тұрған интерфейс
from abc import ABC, abstractmethod


class IPaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, amount: float):
        pass


# 2. Қолданыстағы төлем жүйесі [cite: 101, 109]
class PayPalPaymentProcessor(IPaymentProcessor):
    def process_payment(self, amount: float):
        print(f"PayPal арқылы {amount} $ төлем өңделді.")


# 3. Сыртқы жүйелер (Бөтен интерфейс) [cite: 103, 110, 117]
class StripePaymentService:
    def make_transaction(self, total_amount: float):  # Әдіс аты басқа
        print(f"Stripe арқылы {total_amount} $ транзакция жасалды.")


class SquarePaymentService:  # Тағы бір сыртқы жүйе
    def execute_payment(self, val: float):  # Әдіс аты мүлдем басқа
        print(f"Square арқылы {val} $ төлем орындалды.")


# 4. Адаптерлер [cite: 106, 111]
class StripePaymentAdapter(IPaymentProcessor):
    def __init__(self, stripe_service: StripePaymentService):
        self.stripe_service = stripe_service

    def process_payment(self, amount: float):
        # Біздің process_payment шақырылғанда, ол Stripe-тың make_transaction-ына аударылады
        self.stripe_service.make_transaction(amount)


class SquarePaymentAdapter(IPaymentProcessor):  # Square үшін адаптер
    def __init__(self, square_service: SquarePaymentService):
        self.square_service = square_service

    def process_payment(self, amount: float):
        self.square_service.execute_payment(amount)


# Клиенттік код [cite: 112, 114]
def payment_demo():
    print("\n--- Төлем жүйелерін тексеру ---")

    # Барлық жүйелерді бір интерфейс арқылы басқарамыз
    processors = [
        PayPalPaymentProcessor(),
        StripePaymentAdapter(StripePaymentService()),
        SquarePaymentAdapter(SquarePaymentService())
    ]

    for processor in processors:
        processor.process_payment(150.0)  # Клиент тек осы әдісті біледі


payment_demo()