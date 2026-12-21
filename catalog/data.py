CATEGORIES = {
    "phones": "Смартфони",
    "laptops": "Ноутбуки",
    "audio": "Аудіо",
}

PRODUCTS = [
    {
        "id": 1,
        "name": "Samsung Galaxy A55",
        "category": "phones",
        "price": 15999,
        "in_stock": True,
        "description": """
            <p><strong>Samsung Galaxy A55</strong> — сучасний смартфон
            для роботи, навчання та розваг.</p>
            <ul>
                <li>Яскравий AMOLED-дисплей</li>
                <li>Потужний процесор</li>
                <li>Якісна основна камера</li>
                <li>Підтримка швидкої зарядки</li>
            </ul>
        """
    },
    {
        "id": 2,
        "name": "Motorola G85",
        "category": "phones",
        "price": 9499,
        "in_stock": True,
        "description": """
            <p><strong>Motorola G85</strong> — стильний смартфон
            із сучасним дизайном та великим екраном.</p>
            <ul>
                <li>Якісний OLED-дисплей</li>
                <li>Плавна робота інтерфейсу</li>
                <li>Подвійна основна камера</li>
                <li>Ємний акумулятор</li>
            </ul>
        """
    },
    {
        "id": 3,
        "name": "Lenovo IdeaPad Slim 3",
        "category": "laptops",
        "price": 24999,
        "in_stock": False,
        "description": """
            <p><strong>Lenovo IdeaPad Slim 3</strong> — універсальний
            ноутбук для роботи, навчання та повсякденних завдань.</p>
            <ul>
                <li>Тонкий та легкий корпус</li>
                <li>Широкий дисплей</li>
                <li>Комфортна клавіатура</li>
                <li>Швидкий SSD-накопичувач</li>
            </ul>
            <p><em>Товар тимчасово відсутній на складі.</em></p>
        """
    },
    {
        "id": 4,
        "name": "ASUS Vivobook 15",
        "category": "laptops",
        "price": 21499,
        "in_stock": True,
        "description": """
            <p><strong>ASUS Vivobook 15</strong> — практичний ноутбук
            для офісної роботи, навчання та мультимедіа.</p>
            <ul>
                <li>15,6-дюймовий дисплей</li>
                <li>Сучасний процесор</li>
                <li>Швидкий SSD-накопичувач</li>
                <li>Зручна повнорозмірна клавіатура</li>
            </ul>
        """
    },
    {
        "id": 5,
        "name": "JBL Tune 520BT",
        "category": "audio",
        "price": 1899,
        "in_stock": True,
        "description": """
            <p><strong>JBL Tune 520BT</strong> — бездротові навушники
            для комфортного прослуховування музики.</p>
            <ul>
                <li>Фірмовий звук JBL Pure Bass</li>
                <li>Бездротове підключення Bluetooth</li>
                <li>Легкий та зручний дизайн</li>
                <li>Тривалий час автономної роботи</li>
            </ul>
        """
    },
    {
        "id": 6,
        "name": "JBL Flip 6",
        "category": "audio",
        "price": 4299,
        "in_stock": True,
        "description": """
            <p><strong>JBL Flip 6</strong> — портативна Bluetooth-колонка
            з потужним звуком для дому та відпочинку.</p>
            <ul>
                <li>Потужне стереозвучання</li>
                <li>Захист від води та пилу IP67</li>
                <li>Бездротове підключення Bluetooth</li>
                <li>До 12 годин відтворення музики</li>
            </ul>
        """
    }
]

REVIEWS = {
    1: [("Андрій", 5, "Камера супер, батарея тримає два дні"), ("Ірина", 4, "Трохи важкий")],
    5: [("Максим", 5, "Для метро — ідеально")],
}

PROMO_CODES = {"BLK10": 10, "NEW05": 5}