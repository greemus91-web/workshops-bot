from aiogram.types import ReplyKeyboardMarkup,KeyboardButton,InlineKeyboardMarkup,InlineKeyboardButton

def main_menu():
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Catalog"),KeyboardButton(text="My signups")],[KeyboardButton(text="Profile"),KeyboardButton(text="Reports")]],resize_keyboard=True)

def cancel_keyboard():
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Cancel")]],resize_keyboard=True)

def city_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=city,callback_data="city:"+city)] for city in ["Dushanbe","Khujand","Bokhtar","Kulob"]])

def topics_keyboard(rows):
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=f"{r['title']} ({r['count']})",callback_data=f"topic:{r['id']}")] for r in rows])

def workshops_keyboard(rows):
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=f"{r['title']} - {r['price']} somoni",callback_data=f"workshop:{r['id']}")] for r in rows])

def card_keyboard(workshop_id):
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Sign up",callback_data=f"signup:{workshop_id}")],[InlineKeyboardButton(text=str(i),callback_data=f"rate:{workshop_id}:{i}") for i in range(1,6)]])

def confirm_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Confirm",callback_data="confirm_signup")]])

def cancel_signup_keyboard(signup_id):
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Cancel signup",callback_data=f"cancel_signup:{signup_id}")]])

def reports_keyboard():
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Top 3"),KeyboardButton(text="No signups")],[KeyboardButton(text="Expensive"),KeyboardButton(text="Best clients")],[KeyboardButton(text="Catalog"),KeyboardButton(text="My signups")]],resize_keyboard=True)
