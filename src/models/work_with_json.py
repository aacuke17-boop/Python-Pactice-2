import json
import os

json_users = "storage/users.json"
json_forms = "storage/forms.json"
json_results = "storage/results.json"


def save_users(data):
    os.makedirs("storage", exist_ok=True)
    with open(json_users, 'w') as f:
        json.dump(data, f, indent=4)


def save_tests(data):
    os.makedirs("storage", exist_ok=True)
    with open(json_forms, 'w') as f:
        json.dump(data, f, indent=4)


def save_results(data):
    os.makedirs("storage", exist_ok=True)
    with open(json_results, 'w') as f:
        json.dump(data, f, indent=4)


def load_users():
    if os.path.exists(json_users):
        with open(json_users, 'r') as f:
            return json.load(f)
    else:
        return {
            "mail@gmail.com": {
                "username": "Test user",
                "password": "12345678q"
            },
            "01": {
                "username": "Anonymous",
                "password": "-"
            },
        }


def load_tests():
    if os.path.exists(json_forms):
        with open(json_forms, 'r') as f:
            return json.load(f)
    else:
        return {
            "0000001": {
                "name": "Python Basics",
                "is_test": True,
                "questions": [
                    {
                        "question": "Which keyword is used to create a function in Python?",
                        "answers": {
                            "def": "def",
                            "define": "define",
                            "function": "function"
                        },
                        "correct_answers": [
                            "def"
                        ]
                    },
                    {
                        "question": "Which data type stores decimal numbers?",
                        "answers": {
                            "float": "float",
                            "str": "str",
                            "list": "list"
                        },
                        "correct_answers": [
                            "float"
                        ]
                    },
                    {
                        "question": "Which are valid Python loops?",
                        "answers": {
                            "for": "for",
                            "while": "while",
                            "repeat": "repeat"
                        },
                        "correct_answers": [
                            "for",
                            "while"
                        ]
                    },
                    {
                        "question": "How do you start a comment?",
                        "answers": {
                            "//": "//",
                            "#": "#",
                            "<!--": "<!--"
                        },
                        "correct_answers": [
                            "#"
                        ]
                    },
                    {
                        "question": "Which function prints text?",
                        "answers": {
                            "write": "write",
                            "print": "print",
                            "echo": "echo"
                        },
                        "correct_answers": [
                            "print"
                        ]
                    }
                ],
                "creator": "System"
            },
            "0000002": {
                "name": "Web Development",
                "is_test": True,
                "questions": [
                    {
                        "question": "Which language is used for page styling?",
                        "answers": {
                            "CSS": "CSS",
                            "HTML": "HTML",
                            "Python": "Python"
                        },
                        "correct_answers": [
                            "CSS"
                        ]
                    },
                    {
                        "question": "Which tag creates a paragraph?",
                        "answers": {
                            "<p>": "<p>",
                            "<a>": "<a>",
                            "<img>": "<img>"
                        },
                        "correct_answers": [
                            "<p>"
                        ]
                    },
                    {
                        "question": "Which are programming languages?",
                        "answers": {
                            "JavaScript": "JavaScript",
                            "Python": "Python",
                            "PNG": "PNG"
                        },
                        "correct_answers": [
                            "JavaScript",
                            "Python"
                        ]
                    },
                    {
                        "question": "Which tag inserts an image?",
                        "answers": {
                            "<div>": "<div>",
                            "<img>": "<img>",
                            "<ul>": "<ul>"
                        },
                        "correct_answers": [
                            "<img>"
                        ]
                    },
                    {
                        "question": "Which file extension is used for CSS?",
                        "answers": {
                            ".css": ".css",
                            ".html": ".html",
                            ".py": ".py"
                        },
                        "correct_answers": [
                            ".css"
                        ]
                    }
                ],
                "creator": "System"
            },
            "0000003": {
                "name": "Math Quiz",
                "is_test": True,
                "questions": [
                    {
                        "question": "What is 9 \u00c3\u2014 6?",
                        "answers": {
                            "54": "54",
                            "56": "56",
                            "64": "64"
                        },
                        "correct_answers": [
                            "54"
                        ]
                    },
                    {
                        "question": "Which are even numbers?",
                        "answers": {
                            "8": "8",
                            "11": "11",
                            "14": "14"
                        },
                        "correct_answers": [
                            "8",
                            "14"
                        ]
                    },
                    {
                        "question": "What is the square root of 49?",
                        "answers": {
                            "6": "6",
                            "7": "7",
                            "8": "8"
                        },
                        "correct_answers": [
                            "7"
                        ]
                    },
                    {
                        "question": "What is 100 \u00c3\u00b7 5?",
                        "answers": {
                            "25": "25",
                            "20": "20",
                            "15": "15"
                        },
                        "correct_answers": [
                            "20"
                        ]
                    },
                    {
                        "question": "Which are prime numbers?",
                        "answers": {
                            "7": "7",
                            "9": "9",
                            "11": "11"
                        },
                        "correct_answers": [
                            "7",
                            "11"
                        ]
                    }
                ],
                "creator": "System"
            },
            "0000004": {
                "name": "Science Test",
                "is_test": False,
                "questions": [
                    {
                        "question": "What planet is known as the Red Planet?",
                        "answers": {
                            "Mars": "mars",
                            "Venus": "venus",
                            "Earth": "earth"
                        },
                        "correct_answers": []
                    },
                    {
                        "question": "Which are states of matter?",
                        "answers": {
                            "Solid": "solid",
                            "Liquid": "liquid",
                            "Energy": "energy"
                        },
                        "correct_answers": []
                    },
                    {
                        "question": "What gas do humans breathe in?",
                        "answers": {
                            "Carbon Dioxide": "carbon dioxide",
                            "Oxygen": "oxygen",
                            "Helium": "helium"
                        },
                        "correct_answers": []
                    },
                    {
                        "question": "How many legs does a spider have?",
                        "answers": {
                            "6": "6",
                            "8": "8",
                            "10": "10"
                        },
                        "correct_answers": []
                    },
                    {
                        "question": "Which are mammals?",
                        "answers": {
                            "Dog": "dog",
                            "Whale": "whale",
                            "Snake": "snake"
                        },
                        "correct_answers": []
                    }
                ],
                "creator": "System"
            },
            "0000005": {
                "name": "History Quiz",
                "is_test": True,
                "questions": [
                    {
                        "question": "Who discovered America in 1492?",
                        "answers": {
                            "Christopher Columbus": "Christopher Columbus",
                            "Napoleon": "Napoleon",
                            "Einstein": "Einstein"
                        },
                        "correct_answers": [
                            "Christopher Columbus"
                        ]
                    },
                    {
                        "question": "Which were ancient civilizations?",
                        "answers": {
                            "Romans": "Romans",
                            "Egyptians": "Egyptians",
                            "Canadians": "Canadians"
                        },
                        "correct_answers": [
                            "Romans",
                            "Egyptians"
                        ]
                    },
                    {
                        "question": "In which country were the pyramids built?",
                        "answers": {
                            "India": "India",
                            "Egypt": "Egypt",
                            "China": "China"
                        },
                        "correct_answers": [
                            "Egypt"
                        ]
                    },
                    {
                        "question": "Who was the first president of the USA?",
                        "answers": {
                            "George Washington": "George Washington",
                            "Abraham Lincoln": "Abraham Lincoln",
                            "John Kennedy": "John Kennedy"
                        },
                        "correct_answers": [
                            "George Washington"
                        ]
                    },
                    {
                        "question": "Which were world wars?",
                        "answers": {
                            "World War I": "World War I",
                            "World War II": "World War II",
                            "Cold War": "Cold War"
                        },
                        "correct_answers": [
                            "World War I",
                            "World War II"
                        ]
                    }
                ],
                "creator": "System"
            }
        }


def load_results():
    if os.path.exists(json_results):
        with open(json_results, 'r') as f:
            return json.load(f)
    else:
        return {}
