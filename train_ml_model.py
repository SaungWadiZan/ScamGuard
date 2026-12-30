import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score


# ==========================================
# 1. TRAINING DATASET
# ==========================================

data = [

    # ENGLISH SCAM MESSAGES
    ("Your bank account will be suspended. Verify your details now.", "scam"),
    ("Congratulations! You have won a cash prize. Claim it today.", "scam"),
    ("Send the processing fee to receive your reward.", "scam"),
    ("Your parcel is on hold. Pay the delivery fee using this link.", "scam"),
    ("Your account has been locked. Click here to restore access.", "scam"),
    ("You must transfer money immediately to avoid account closure.", "scam"),
    ("We detected unusual activity. Send your password to verify.", "scam"),
    ("You have been selected for a free gift. Pay shipping first.", "scam"),
    ("Your mobile wallet will expire today. Verify your PIN.", "scam"),
    ("An urgent payment is required to release your prize.", "scam"),
    ("Your tax refund is ready. Enter your bank details here.", "scam"),
    ("You won a lottery you never entered. Claim your money now.", "scam"),
    ("Your payment failed. Use this link and enter your card details.", "scam"),
    ("Send your OTP to confirm your identity.", "scam"),
    ("Your job application is approved. Pay the registration fee.", "scam"),
    ("Your computer is infected. Call this number immediately.", "scam"),
    ("Invest today and receive guaranteed profits every week.", "scam"),
    ("Your account will be blocked unless you verify your password.", "scam"),
    ("Pay a small fee to unlock your free smartphone.", "scam"),
    ("We are from your bank. Tell us your security code.", "scam"),
    ("Your subscription will be cancelled. Update your card details.", "scam"),
    ("A relative needs emergency money. Transfer funds now.", "scam"),
    ("You have an unpaid fine. Pay through this unfamiliar link.", "scam"),
    ("Your online account has suspicious activity. Share your OTP.", "scam"),
    ("Deposit money now to double your investment tomorrow.", "scam"),
    ("You have received a gift card. Enter your password to claim.", "scam"),
    ("Your package cannot be delivered until you pay this fee.", "scam"),
    ("Act now or your bank account will be permanently closed.", "scam"),
    ("Send your identity document and bank details to receive a loan.", "scam"),
    ("Your account is at risk. Click this link to prevent loss.", "scam"),
    ("Pay the verification charge before receiving your salary.", "scam"),
    ("You are selected for a special reward. Contact this number.", "scam"),
    ("Your card has been blocked. Reply with your PIN.", "scam"),
    ("Transfer money to this account to confirm your booking.", "scam"),
    ("Your account needs urgent verification through this link.", "scam"),
    ("You can earn huge profits with no risk. Invest immediately.", "scam"),
    ("Your bank representative needs your password for verification.", "scam"),
    ("Claim your free prize by paying a small administration fee.", "scam"),
    ("Your phone number won a lucky draw. Send your personal details.", "scam"),
    ("Your account will be deleted unless you act immediately.", "scam"),
    ("We need your OTP to stop an unauthorized transaction.", "scam"),
    ("Pay now to avoid legal action against your account.", "scam"),
    ("Your loan is approved. Send an upfront fee to receive it.", "scam"),
    ("Click this link to receive your unexpected cash reward.", "scam"),
    ("Your bank security team requires your card number and PIN.", "scam"),
    ("You must pay a clearance fee before collecting your parcel.", "scam"),
    ("Send money to unlock your frozen wallet.", "scam"),
    ("Your account has been compromised. Share your login details.", "scam"),
    ("You have won a prize. Do not tell anyone before claiming it.", "scam"),
    ("Pay immediately to prevent your service from being disconnected.", "scam"),

    # ENGLISH LEGITIMATE MESSAGES
    ("Your bank statement is now available in the official app.", "legitimate"),
    ("Your payment of 25 dollars was completed successfully.", "legitimate"),
    ("Please visit our office during normal business hours.", "legitimate"),
    ("Your package has been shipped and is on its way.", "legitimate"),
    ("The university registration deadline is next Friday.", "legitimate"),
    ("Your monthly electricity bill is available online.", "legitimate"),
    ("Please contact customer support using the official website.", "legitimate"),
    ("Your appointment is confirmed for Monday morning.", "legitimate"),
    ("The bank will never ask for your password or OTP.", "legitimate"),
    ("Your salary has been deposited into your account.", "legitimate"),
    ("Please bring your student ID to the examination hall.", "legitimate"),
    ("Your order has been received and is being processed.", "legitimate"),
    ("The meeting has been moved to the afternoon.", "legitimate"),
    ("You can reset your password through the official application.", "legitimate"),
    ("Your insurance policy document is ready to download.", "legitimate"),
    ("Please review the payment receipt attached to this email.", "legitimate"),
    ("The school will announce examination results next week.", "legitimate"),
    ("Your subscription renews next month. You can manage it online.", "legitimate"),
    ("The delivery driver will contact you before arrival.", "legitimate"),
    ("Please check the official website for updated information.", "legitimate"),
    ("Your transaction receipt is available in your banking app.", "legitimate"),
    ("The company will never request your PIN by phone.", "legitimate"),
    ("Your class starts at nine o'clock tomorrow morning.", "legitimate"),
    ("The library will be closed during the public holiday.", "legitimate"),
    ("Please submit your assignment before the deadline.", "legitimate"),
    ("Your refund has been processed successfully.", "legitimate"),
    ("The bank branch will open at its usual time tomorrow.", "legitimate"),
    ("Your appointment reminder has been sent.", "legitimate"),
    ("The parcel was delivered to your registered address.", "legitimate"),
    ("You can review your account activity in the official app.", "legitimate"),
    ("The training session will take place online.", "legitimate"),
    ("Please keep your account password private.", "legitimate"),
    ("Your electricity payment was received successfully.", "legitimate"),
    ("The university has published the new semester timetable.", "legitimate"),
    ("Your flight booking confirmation is attached.", "legitimate"),
    ("Please call the official support number if you need help.", "legitimate"),
    ("Your order is ready for collection at the store.", "legitimate"),
    ("The bank has updated its privacy policy.", "legitimate"),
    ("Your monthly internet bill is due next week.", "legitimate"),
    ("Please check your email for the meeting invitation.", "legitimate"),
    ("The payment deadline is stated on your invoice.", "legitimate"),
    ("Your account login was successful.", "legitimate"),
    ("The company will send an official receipt after payment.", "legitimate"),
    ("Please use the official website to track your parcel.", "legitimate"),
    ("Your course enrollment has been confirmed.", "legitimate"),
    ("The service maintenance is scheduled for Sunday.", "legitimate"),
    ("Your bank card is ready for collection at the branch.", "legitimate"),
    ("The examination schedule is available on the student portal.", "legitimate"),
    ("Your application is currently under review.", "legitimate"),
    ("Please read the terms and conditions before registering.", "legitimate"),

    # BURMESE SCAM MESSAGES
    ("သင့်ဘဏ်အကောင့်ကို ပိတ်သိမ်းတော့မည်။ ချက်ချင်းအတည်ပြုပါ။", "scam"),
    ("ဂုဏ်ယူပါတယ်။ သင် ဆုမဲပေါက်ပါသည်။ ငွေလွှဲပြီး ဆုယူပါ။", "scam"),
    ("ဆုကြေးငွေရရှိရန် အရင်ဆုံး ငွေပေးချေပါ။", "scam"),
    ("သင့်အကောင့်ပိတ်တော့မည်။ ယခုပင် ငွေလွှဲပေးပါ။", "scam"),
    ("သင့်ဖုန်းနံပါတ် ဆုမဲပေါက်ပါသည်။ ကိုယ်ရေးအချက်အလက်ပေးပါ။", "scam"),
    ("သင့်ဘဏ်အကောင့် လုံခြုံရေးအတွက် OTP ပေးပို့ပါ။", "scam"),
    ("ချေးငွေရရှိရန် ကြိုတင်ဝန်ဆောင်ခ ပေးသွင်းပါ။", "scam"),
    ("သင့်အကောင့်ကို ပြန်ဖွင့်ရန် ဒီလင့်ခ်ကို နှိပ်ပါ။", "scam"),
    ("အမြန်ငွေလွှဲပါ။ မဟုတ်ပါက သင့်အကောင့် ပိတ်သွားမည်။", "scam"),
    ("အခမဲ့လက်ဆောင်ရရန် ပို့ဆောင်ခ အရင်ပေးပါ။", "scam"),
    ("သင့်စကားဝှက်ကို ပေးပါ။ အကောင့်စစ်ဆေးရန် လိုအပ်ပါသည်။", "scam"),
    ("ထီပေါက်ငွေရရန် မှတ်ပုံတင်ကြေး ပေးသွင်းပါ။", "scam"),
    ("သင့်ပိုက်ဆံအိတ် အကောင့်ပိတ်တော့မည်။ PIN ပေးပါ။", "scam"),
    ("ငွေမလွှဲပါက သင့်ဝန်ဆောင်မှု ရပ်ဆိုင်းမည်။", "scam"),
    ("ယနေ့ပင် ရင်းနှီးမြှုပ်နှံပါ။ အမြတ်ငွေ အာမခံပါသည်။", "scam"),
    ("သင့်ပါဆယ်ရရှိရန် ပို့ဆောင်ခ အမြန်ပေးချေပါ။", "scam"),
    ("သင့်အကောင့်တွင် ပြဿနာရှိနေသည်။ OTP ပေးပို့ပါ။", "scam"),
    ("အကောင့်ပြန်လည်အသက်သွင်းရန် ငွေပေးချေရမည်။", "scam"),
    ("အခမဲ့ဖုန်းရရှိရန် စာရင်းသွင်းခ ပေးသွင်းပါ။", "scam"),
    ("သင့်ဘဏ်မှ ဖြစ်ပါသည်။ လျှို့ဝှက်နံပါတ်ကို ပြောပြပါ။", "scam"),
    ("အရေးကြီးပါသည်။ ယခုပင် သင့်အချက်အလက်များ ပေးပို့ပါ။", "scam"),
    ("အလုပ်ရရှိရန် အရင်ဆုံး အာမခံငွေ ပေးသွင်းပါ။", "scam"),
    ("သင့်အကောင့်ကို ဖျက်သိမ်းမည်။ ဒီလင့်ခ်ကို နှိပ်ပါ။", "scam"),
    ("ဆုကြေးငွေထုတ်ယူရန် ဘဏ်အကောင့်နံပါတ် ပေးပါ။", "scam"),
    ("ငွေသွင်းပြီးပါက နှစ်ဆပြန်ရမည်ဟု အာမခံပါသည်။", "scam"),
    ("သင့်ကတ် PIN နံပါတ်ကို အတည်ပြုရန် ပေးပို့ပါ။", "scam"),
    ("အခွန်ပြန်အမ်းငွေရရှိရန် ဘဏ်အချက်အလက် ပေးပါ။", "scam"),
    ("သင့်အကောင့် လုံခြုံရေးအတွက် စကားဝှက် ပေးပို့ပါ။", "scam"),
    ("ယခုပင် ငွေပေးချေပါ။ မဟုတ်ပါက အရေးယူခံရမည်။", "scam"),
    ("သင့်ဖုန်းဘေလ် ဆုမဲပေါက်ပါသည်။ ဆုထုတ်ရန် ငွေလွှဲပါ။", "scam"),
    ("ငွေကြေးဆုရရှိရန် အကောင့်အတည်ပြုခ ပေးသွင်းပါ။", "scam"),
    ("သင့်အကောင့်ကို ကာကွယ်ရန် OTP ကို ပြောပြပါ။", "scam"),
    ("အမြတ်ငွေများစွာရရှိရန် ယနေ့ပင် ငွေသွင်းပါ။", "scam"),
    ("သင့်အကောင့်ကို ပိတ်မည်ဖြစ်သောကြောင့် ချက်ချင်းဆက်သွယ်ပါ။", "scam"),
    ("ပါဆယ်ထုတ်ယူရန် အခကြေးငွေ လွှဲပေးပါ။", "scam"),
    ("သင့်ကိုယ်ရေးအချက်အလက်များ မပေးပါက ဆုဆုံးရှုံးမည်။", "scam"),
    ("အကောင့်ပြန်ဖွင့်ရန် ဒီနေ့ ငွေပေးချေပါ။", "scam"),
    ("သင့်ဘဏ်အကောင့် စစ်ဆေးရန် ကတ်နံပါတ်နှင့် PIN ပေးပါ။", "scam"),
    ("အခမဲ့လက်ဆောင်ရရှိရန် အရင်ဆုံး ငွေလွှဲပါ။", "scam"),
    ("သင့်အကောင့်တွင် မသင်္ကာဖွယ်လုပ်ဆောင်မှုရှိသည်။ OTP ပေးပါ။", "scam"),
    ("အလုပ်ခန့်ထားရန် မှတ်ပုံတင်ကြေး အမြန်ပေးသွင်းပါ။", "scam"),
    ("သင့်ချေးငွေကို ရရှိရန် ဝန်ဆောင်ခ ပေးရမည်။", "scam"),
    ("သင့်ဘဏ်အကောင့် ပိတ်သွားမည်။ အချက်အလက် အတည်ပြုပါ။", "scam"),
    ("ထီပေါက်ငွေ ထုတ်ယူရန် အရင်ဆုံး ငွေသွင်းပါ။", "scam"),
    ("သင့်ဖုန်းနံပါတ်ကို ရွေးချယ်ထားပါသည်။ ဆုယူရန် ဆက်သွယ်ပါ။", "scam"),
    ("သင့်ငွေစာရင်းကို ကာကွယ်ရန် PIN ပေးပို့ပါ။", "scam"),
    ("ယခုပင် ငွေလွှဲပါ။ အချိန်မရှိတော့ပါ။", "scam"),
    ("သင့်အကောင့်ကို အတည်ပြုရန် လျှို့ဝှက်နံပါတ် ပေးပါ။", "scam"),
    ("ဆုငွေထုတ်ယူရန် ဘဏ်အကောင့်သို့ ငွေလွှဲပါ။", "scam"),
    ("သင့်ဝန်ဆောင်မှု ဆက်လက်အသုံးပြုရန် ငွေပေးချေပါ။", "scam"),

    # BURMESE LEGITIMATE MESSAGES
    ("မနက်ဖြန် ကျောင်းတက်ရမည်။", "legitimate"),
    ("သင့်ဘဏ်စာရင်းရှင်းတမ်းကို App တွင် ကြည့်ရှုနိုင်ပါသည်။", "legitimate"),
    ("ယနေ့ ညနေ အစည်းအဝေးရှိပါသည်။", "legitimate"),
    ("သင့်ငွေပေးချေမှု အောင်မြင်ပါသည်။", "legitimate"),
    ("ပါဆယ်ပစ္စည်းကို ပို့ဆောင်ပြီးပါပြီ။", "legitimate"),
    ("တက္ကသိုလ်စာမေးပွဲ အချိန်ဇယား ထုတ်ပြန်ပြီးပါပြီ။", "legitimate"),
    ("ကျေးဇူးပြု၍ ကျောင်းသားကတ် ယူလာပါ။", "legitimate"),
    ("သင့်လစာကို ဘဏ်အကောင့်သို့ ထည့်သွင်းပြီးပါပြီ။", "legitimate"),
    ("လျှပ်စစ်မီတာခကို လာမည့်အပတ်တွင် ပေးဆောင်ရမည်။", "legitimate"),
    ("တရားဝင်ဝက်ဘ်ဆိုက်တွင် သတင်းအချက်အလက်များ ကြည့်ရှုပါ။", "legitimate"),
    ("သင့်ချိန်းဆိုမှုကို အတည်ပြုပြီးပါပြီ။", "legitimate"),
    ("ကျောင်းပိတ်ရက်ကို မနက်ဖြန် ကြေညာပါမည်။", "legitimate"),
    ("သင့်အော်ဒါကို လက်ခံရရှိပြီး ပြင်ဆင်နေပါသည်။", "legitimate"),
    ("ဘဏ်သည် သင့် PIN နံပါတ်ကို ဖုန်းဖြင့် မမေးပါ။", "legitimate"),
    ("သင့်ငွေလွှဲပြေစာကို App တွင် ကြည့်နိုင်ပါသည်။", "legitimate"),
    ("မနက်ဖြန် သင်တန်းကို အွန်လိုင်းမှ တက်ရောက်နိုင်ပါသည်။", "legitimate"),
    ("စာမေးပွဲအတွက် ကျောင်းသားကတ် ယူလာရန် မမေ့ပါနှင့်။", "legitimate"),
    ("သင့်ပါဆယ်ကို လိပ်စာသို့ ပို့ဆောင်ပြီးပါပြီ။", "legitimate"),
    ("ဘဏ်ခွဲသည် ပုံမှန်အချိန်အတိုင်း ဖွင့်လှစ်ပါမည်။", "legitimate"),
    ("သင့်အင်တာနက်ဘေလ်ကို အွန်လိုင်းမှ ပေးချေနိုင်ပါသည်။", "legitimate"),
    ("သင့်အီးမေးလ်သို့ အစည်းအဝေးဖိတ်စာ ပို့ထားပါသည်။", "legitimate"),
    ("သင့်လျှောက်လွှာကို စစ်ဆေးနေဆဲ ဖြစ်ပါသည်။", "legitimate"),
    ("ကျေးဇူးပြု၍ သင့်စကားဝှက်ကို လုံခြုံစွာ ထိန်းသိမ်းပါ။", "legitimate"),
    ("သင်တန်းစာရင်းသွင်းမှု အောင်မြင်ပါသည်။", "legitimate"),
    ("စာကြည့်တိုက်သည် တနင်္ဂနွေနေ့တွင် ပိတ်ပါမည်။", "legitimate"),
    ("သင့်အာမခံစာရွက်စာတမ်းကို ဒေါင်းလုဒ်လုပ်နိုင်ပါသည်။", "legitimate"),
    ("ကျောင်းလခပေးချေမှုကို လက်ခံရရှိပါသည်။", "legitimate"),
    ("သင့်အော်ဒါကို ဆိုင်တွင် လာရောက်ထုတ်ယူနိုင်ပါသည်။", "legitimate"),
    ("ဘဏ်၏ တရားဝင် App မှတစ်ဆင့် အကောင့်လှုပ်ရှားမှုများကို ကြည့်ရှုပါ။", "legitimate"),
    ("သင့်လေယာဉ်လက်မှတ် အတည်ပြုချက်ကို ပေးပို့ထားပါသည်။", "legitimate"),
    ("အတန်းချိန်ကို နံနက် ကိုးနာရီတွင် စတင်ပါမည်။", "legitimate"),
    ("သင့်လစဉ်ငွေတောင်းခံလွှာကို ရရှိနိုင်ပါပြီ။", "legitimate"),
    ("ကျေးဇူးပြု၍ တရားဝင်ဖောက်သည်ဝန်ဆောင်မှုကို ဆက်သွယ်ပါ။", "legitimate"),
    ("သင့်ပြန်အမ်းငွေကို အောင်မြင်စွာ လုပ်ဆောင်ပြီးပါပြီ။", "legitimate"),
    ("တက္ကသိုလ်ဝင်ခွင့်ရလဒ်ကို နောက်အပတ်တွင် ကြေညာပါမည်။", "legitimate"),
    ("သင့်အကောင့်သို့ အောင်မြင်စွာ ဝင်ရောက်ပြီးပါပြီ။", "legitimate"),
    ("စာမေးပွဲရလဒ်ကို ကျောင်းဝက်ဘ်ဆိုက်တွင် ကြည့်ရှုနိုင်ပါသည်။", "legitimate"),
    ("သင့်ဖုန်းဘေလ်ကို အောင်မြင်စွာ ဖြည့်သွင်းပြီးပါပြီ။", "legitimate"),
    ("အစည်းအဝေးကို လာမည့်တနင်္လာနေ့သို့ ရွှေ့ဆိုင်းထားပါသည်။", "legitimate"),
    ("သင့်ငွေပေးချေမှုပြေစာကို အီးမေးလ်ဖြင့် ပို့ထားပါသည်။", "legitimate"),
    ("သင့်အကောင့်စကားဝှက်ကို တရားဝင် App မှ ပြောင်းလဲနိုင်ပါသည်။", "legitimate"),
    ("ကျောင်းသားများသည် Assignment ကို သတ်မှတ်ရက်မတိုင်မီ တင်ရမည်။", "legitimate"),
    ("သင့်အင်တာနက်ဝန်ဆောင်မှု ပြုပြင်ထိန်းသိမ်းမှုကို တနင်္ဂနွေနေ့တွင် ပြုလုပ်ပါမည်။", "legitimate"),
    ("သင့်ဘဏ်ကတ်ကို ဘဏ်ခွဲတွင် လာရောက်ထုတ်ယူနိုင်ပါသည်။", "legitimate"),
    ("သင့်လျှောက်လွှာကို လက်ခံရရှိပါသည်။", "legitimate"),
    ("သင့်အော်ဒါပစ္စည်းကို ပို့ဆောင်ရန် ပြင်ဆင်နေပါသည်။", "legitimate"),
    ("ကျောင်းစာကြည့်တိုက်ကို နံနက် ရှစ်နာရီတွင် ဖွင့်ပါမည်။", "legitimate"),
    ("သင့်ငွေလွှဲမှတ်တမ်းကို တရားဝင်ဘဏ် App တွင် ကြည့်ရှုပါ။", "legitimate"),
    ("သင်တန်းအချိန်ဇယားကို ကျောင်းဝက်ဘ်ဆိုက်တွင် တင်ထားပါသည်။", "legitimate"),
    ("သင့်ချိန်းဆိုမှုအတွက် အတည်ပြုစာ ပို့ထားပါသည်။", "legitimate"),

    # MIXED BURMESE + ENGLISH SCAM MESSAGES
    ("Your account ပိတ်တော့မည်။ Verify now.", "scam"),
    ("Congratulations! သင် ဆုမဲပေါက်ပါသည်။ Claim now.", "scam"),
    ("သင့် bank account ကို ပိတ်မည်။ Send OTP now.", "scam"),
    ("ငွေလွှဲပြီးမှသာ your prize ကို ရရှိမည်။", "scam"),
    ("Your wallet ပိတ်တော့မည်။ PIN ပေးပါ။", "scam"),
    ("Free gift ရရှိရန် shipping fee အရင်ပေးပါ။", "scam"),
    ("သင့် account ကို verify လုပ်ရန် password ပေးပါ။", "scam"),
    ("Urgent! သင့်ဘဏ်အကောင့်ကို အမြန်စစ်ဆေးပါ။", "scam"),
    ("သင့် loan approved ဖြစ်ပါသည်။ Processing fee ပေးပါ။", "scam"),
    ("Your parcel ရရှိရန် payment လုပ်ပေးပါ။", "scam"),
    ("OTP ပေးမှ သင့် account ကို ပြန်ဖွင့်နိုင်မည်။", "scam"),
    ("သင် lucky draw ပေါက်ပါသည်။ Transfer money now.", "scam"),
    ("Your bank က ပြောတာပါ။ PIN နံပါတ် ပေးပါ။", "scam"),
    ("အကောင့်ပိတ်မည်။ Click this link immediately.", "scam"),
    ("သင့် prize ကို claim လုပ်ရန် registration fee ပေးပါ။", "scam"),
    ("Send money now မဟုတ်ရင် account ပိတ်မည်။", "scam"),
    ("သင့် password ကိုပေးပါ။ Security verification လုပ်ရန်ပါ။", "scam"),
    ("Free phone ရရှိရန် delivery fee လွှဲပါ။", "scam"),
    ("သင့် account suspended ဖြစ်နေသည်။ Verify your PIN.", "scam"),
    ("Investment လုပ်ပါ။ Guaranteed profit ရရှိမည်။", "scam"),
    ("သင့် OTP ကို ပေးပါ။ Transaction ကို ရပ်တန့်ပေးမည်။", "scam"),
    ("Your salary ရရှိရန် processing fee ပေးရမည်။", "scam"),
    ("Pay now မဟုတ်ပါက သင့် service ပိတ်မည်။", "scam"),
    ("သင့် bank details ပေးပါ။ Refund ရရှိမည်။", "scam"),
    ("Claim your reward by transferring money today.", "scam"),

    # MIXED BURMESE + ENGLISH LEGITIMATE MESSAGES
    ("Your payment အောင်မြင်ပါသည်။ Thank you.", "legitimate"),
    ("မနက်ဖြန် meeting ကို online မှ တက်ရောက်ပါ။", "legitimate"),
    ("Your package ကို ပို့ဆောင်ပြီးပါပြီ။", "legitimate"),
    ("ကျောင်း assignment ကို deadline မတိုင်မီ submit လုပ်ပါ။", "legitimate"),
    ("Your bank statement ကို official app မှာ ကြည့်ပါ။", "legitimate"),
    ("သင့် appointment ကို confirmed လုပ်ပြီးပါပြီ။", "legitimate"),
    ("Please check your email ထဲက receipt ကို ကြည့်ပါ။", "legitimate"),
    ("မနက်ဖြန် class ကို 9 AM မှာ စပါမည်။", "legitimate"),
    ("Your order ကို လက်ခံရရှိပြီးပါပြီ။", "legitimate"),
    ("ကျေးဇူးပြု၍ official website ကို အသုံးပြုပါ။", "legitimate"),
    ("သင့် salary ကို bank account ထဲ ထည့်ပြီးပါပြီ။", "legitimate"),
    ("The exam timetable ကို website မှာ တင်ထားပါသည်။", "legitimate"),
    ("သင့် application ကို review လုပ်နေပါသည်။", "legitimate"),
    ("Your subscription သည် နောက်လတွင် renew ဖြစ်ပါမည်။", "legitimate"),
    ("ကျေးဇူးပြု၍ customer support ကို ဆက်သွယ်ပါ။", "legitimate"),
    ("သင့် refund ကို successfully process လုပ်ပြီးပါပြီ။", "legitimate"),
    ("The library သည် Sunday တွင် ပိတ်ပါမည်။", "legitimate"),
    ("သင့် account activity ကို official app မှာ ကြည့်နိုင်ပါသည်။", "legitimate"),
    ("Please bring your student ID မမေ့ပါနှင့်။", "legitimate"),
    ("သင့် flight booking ကို confirmed လုပ်ပြီးပါပြီ။", "legitimate"),
    ("Your electricity bill ကို online မှ ပေးချေနိုင်ပါသည်။", "legitimate"),
    ("သင့် course registration အောင်မြင်ပါသည်။", "legitimate"),
    ("The meeting ကို Monday သို့ ရွှေ့ထားပါသည်။", "legitimate"),
    ("သင့် transaction receipt ကို email ဖြင့် ပို့ထားပါသည်။", "legitimate"),
    ("Please use the official app to check your account.", "legitimate"),
]


# ==========================================
# 2. PREPARE DATA
# ==========================================

df = pd.DataFrame(data, columns=["message", "label"])

df = df.drop_duplicates(subset=["message"])

print("Total messages:", len(df))
print("\nClass distribution:")
print(df["label"].value_counts())

X = df["message"]
y = df["label"]


# ==========================================
# 3. SPLIT DATA
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)


# ==========================================
# 4. BUILD ML MODEL
# ==========================================

model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            analyzer="char",
            ngram_range=(2, 5),
            max_features=5000
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            class_weight="balanced",
            random_state=42
        )
    )
])


# ==========================================
# 5. TRAIN MODEL
# ==========================================

print("\nTraining model...")

model.fit(X_train, y_train)


# ==========================================
# 6. EVALUATE MODEL
# ==========================================

predictions = model.predict(X_test)

print("\nModel Accuracy:")
print(accuracy_score(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))


# ==========================================
# 7. SAVE MODEL
# ==========================================

os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/scam_ml_model.pkl")

print("\nModel saved successfully!")