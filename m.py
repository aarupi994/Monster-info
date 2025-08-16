import requests
from telegram.ext import Updater, CommandHandler

BOT_TOKEN = "8126998281:AAFMsMb9oVc3RoF8m7NFcP6ZMuCfqfPde6M"

def get_rc(update, context):
    if not context.args:
        update.message.reply_text("❌ Gadi number likho. Example: /rc BR06AA1234")
        return

    rc = context.args[0]
    api_url = f"https://api-vehicle-osint.vercel.app/?rc={rc}"

    try:
        resp = requests.get(api_url)
        data = resp.json()

        if "error" in data:
            update.message.reply_text(f"❌ {data['error']}")
        else:
            msg = f"""
🚗 *Vehicle Information*  
RC Number: {data.get('rc_number','N/A')}  
Owner: {data.get('owner_name','N/A')}  
Father's Name: {data.get('father_name','N/A')}  
Model: {data.get('model_name','N/A')}  
Maker Model: {data.get('maker_model','N/A')}  
Class: {data.get('vehicle_class','N/A')}  
Fuel: {data.get('fuel_type','N/A')}  
Registration Date: {data.get('registration_date','N/A')}  
Insurance: {data.get('insurance_company','N/A')}  
Insurance Expiry: {data.get('insurance_expiry','N/A')}  
Fitness Upto: {data.get('fitness_upto','N/A')}  
Tax Upto: {data.get('tax_upto','N/A')}  
RTO: {data.get('rto','N/A')}  
Address: {data.get('address','N/A')}  
City: {data.get('city','N/A')}  
Phone: {data.get('phone','N/A')}
"""
            update.message.reply_text(msg, parse_mode="Markdown")

    except Exception as e:
        update.message.reply_text("⚠️ API error: " + str(e))


updater = Updater(BOT_TOKEN, use_context=True)
dp = updater.dispatcher
dp.add_handler(CommandHandler("rc", get_rc))

print("Bot chal raha hai...")
updater.start_polling()
updater.idle()
