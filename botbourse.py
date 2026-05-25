import yfinance as yf
import pandas_ta as ta
from groq import Groq
import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# ===== CLÉS (idéalement plus tard: variables d'environnement) =====
GROQ_KEY = "import yfinance as yf
import pandas_ta as ta
from groq import Groq
import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# ===== CLÉS (idéalement plus tard: variables d'environnement) =====
GROQ_KEY = "import yfinance as yf
import pandas_ta as ta
from groq import Groq
import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# ===== CLÉS (idéalement plus tard: variables d'environnement) =====
GROQ_KEY = "..."
NEWS_KEY = "..."

GMAIL_ADDRESS = "..."
GMAIL_APP_PASSWORD = "..."
EMAIL_DESTINATAIRE = "..."

client = Groq(api_key=GROQ_KEY)

# ===== PORTEFEUILLE =====
portefeuille = {
    "NXI.PA": {"nom": "Nexity", "quantite": 2784, "prix_achat": 8.798},
    "SOI.PA": {"nom": "Soitec", "quantite": 149, "prix_achat": 162.359},
    "STMPA.PA": {"nom": "STMicroelectronics", "quantite": 451, "prix_achat": 54.338},
    "VLA.PA": {"nom": "Valneva", "quantite": 9402, "prix_achat": 2.585},
}

indices = {
    "^FCHI": "CAC 40",
    "^IXIC": "Nasdaq",
    "^GSPC": "S&P 500",
    "^STOXX50E": "Euro Stoxx 50",
}

# ===== DONNÉES =====
def get_indicateurs(ticker):
    try:
        data = yf.Ticker(ticker).history(period="6mo", interval="1d", auto_adjust=True)

        if data.empty or len(data) < 20:
            return None

        data["RSI"] = ta.rsi(data["Close"], length=14)
        macd = ta.macd(data["Close"])

        data["MACD"] = macd["MACD_12_26_9"]
        data["Signal"] = macd["MACDs_12_26_9"]
        data["MM20"] = ta.sma(data["Close"], length=20)
        data["MM50"] = ta.sma(data["Close"], length=50)

        prix = float(data["Close"].iloc[-1])
        variation = float(((data["Close"].iloc[-1] - data["Close"].iloc[-2]) / data["Close"].iloc[-2]) * 100)

        return {
            "prix": prix,
            "variation": variation,
            "rsi": float(data["RSI"].iloc[-1]),
            "macd": float(data["MACD"].iloc[-1]),
            "signal": float(data["Signal"].iloc[-1]),
        }

    except:
        return None


# ===== EMAIL =====
def envoyer_email(sujet, contenu):
    try:
        msg = MIMEMultipart()
        msg["From"] = GMAIL_ADDRESS
        msg["To"] = EMAIL_DESTINATAIRE
        msg["Subject"] = sujet
        msg.attach(MIMEText(contenu, "plain", "utf-8"))

        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
        server.sendmail(GMAIL_ADDRESS, EMAIL_DESTINATAIRE, msg.as_string())
        server.quit()

        print("Email envoyé")

    except Exception as e:
        print("Erreur email:", e)


# ===== ANALYSE =====
def analyser():

    print(f"\nAnalyse en cours... {datetime.now().strftime('%d/%m/%Y %H:%M')}")

    rapport_indices = ""
    for ticker, nom in indices.items():
        d = get_indicateurs(ticker)
        if d:
            emoji = "🟢" if d["variation"] > 0 else "🔴"
            rapport_indices += f"{emoji} {nom}: {d['variation']:+.2f}%\n"

    lignes = ""
    valeur_totale = 0
    invest_total = 0

    for ticker, info in portefeuille.items():
        d = get_indicateurs(ticker)
        if d:
            valeur = d["prix"] * info["quantite"]
            invest = info["prix_achat"] * info["quantite"]

            valeur_totale += valeur
            invest_total += invest

            pct = ((d["prix"] - info["prix_achat"]) / info["prix_achat"]) * 100

            if d["rsi"] > 70 and d["macd"] < d["signal"]:
                reco = "🔴 VENDRE"
            elif d["rsi"] < 30:
                reco = "🟢 ACHETER"
            else:
                reco = "⚪ CONSERVER"

            emoji = "🟢" if valeur > invest else "🔴"

            lignes += f"{emoji} {info['nom']} {d['prix']:.2f}€ ({pct:+.1f}%) -> {reco}\n"

    pv = valeur_totale - invest_total
    pct_total = (pv / invest_total) * 100

    # ===== IA =====
    prompt = f"""
Analyse rapide bourse (4 lignes max)

MARCHES:
{rapport_indices}

PORTFEUILLE:
{lignes}

Donne:
- tendance
- meilleure action
- risque principal
- conseil simple
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    ia = response.choices[0].message.content

    heure = datetime.now().strftime("%d/%m %H:%M")

    contenu = f"""
{heure} | {pv:+.0f}€ ({pct_total:+.1f}%)

MARCHES:
{rapport_indices}

ACTIONS:
{lignes}

IA:
{ia}
"""

    print(contenu)

    envoyer_email(f"BOT BOURSE {heure}", contenu)


# ===== EXECUTION (IMPORTANT POUR RENDER) =====
if __name__ == "__main__":
    analyser()"
NEWS_KEY = "TON_NEWS_KEY"

GMAIL_ADDRESS = "TON_EMAIL@gmail.com"
GMAIL_APP_PASSWORD = "TON_APP_PASSWORD"
EMAIL_DESTINATAIRE = "TON_EMAIL@gmail.com"

client = Groq(api_key=GROQ_KEY)

# ===== PORTEFEUILLE =====
portefeuille = {
    "NXI.PA": {"nom": "Nexity", "quantite": 2784, "prix_achat": 8.798},
    "SOI.PA": {"nom": "Soitec", "quantite": 149, "prix_achat": 162.359},
    "STMPA.PA": {"nom": "STMicroelectronics", "quantite": 451, "prix_achat": 54.338},
    "VLA.PA": {"nom": "Valneva", "quantite": 9402, "prix_achat": 2.585},
}

indices = {
    "^FCHI": "CAC 40",
    "^IXIC": "Nasdaq",
    "^GSPC": "S&P 500",
    "^STOXX50E": "Euro Stoxx 50",
}

# ===== DONNÉES =====
def get_indicateurs(ticker):
    try:
        data = yf.Ticker(ticker).history(period="6mo", interval="1d", auto_adjust=True)

        if data.empty or len(data) < 20:
            return None

        data["RSI"] = ta.rsi(data["Close"], length=14)
        macd = ta.macd(data["Close"])

        data["MACD"] = macd["MACD_12_26_9"]
        data["Signal"] = macd["MACDs_12_26_9"]
        data["MM20"] = ta.sma(data["Close"], length=20)
        data["MM50"] = ta.sma(data["Close"], length=50)

        prix = float(data["Close"].iloc[-1])
        variation = float(((data["Close"].iloc[-1] - data["Close"].iloc[-2]) / data["Close"].iloc[-2]) * 100)

        return {
            "prix": prix,
            "variation": variation,
            "rsi": float(data["RSI"].iloc[-1]),
            "macd": float(data["MACD"].iloc[-1]),
            "signal": float(data["Signal"].iloc[-1]),
        }

    except:
        return None


# ===== EMAIL =====
def envoyer_email(sujet, contenu):
    try:
        msg = MIMEMultipart()
        msg["From"] = GMAIL_ADDRESS
        msg["To"] = EMAIL_DESTINATAIRE
        msg["Subject"] = sujet
        msg.attach(MIMEText(contenu, "plain", "utf-8"))

        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
        server.sendmail(GMAIL_ADDRESS, EMAIL_DESTINATAIRE, msg.as_string())
        server.quit()

        print("Email envoyé")

    except Exception as e:
        print("Erreur email:", e)


# ===== ANALYSE =====
def analyser():

    print(f"\nAnalyse en cours... {datetime.now().strftime('%d/%m/%Y %H:%M')}")

    rapport_indices = ""
    for ticker, nom in indices.items():
        d = get_indicateurs(ticker)
        if d:
            emoji = "🟢" if d["variation"] > 0 else "🔴"
            rapport_indices += f"{emoji} {nom}: {d['variation']:+.2f}%\n"

    lignes = ""
    valeur_totale = 0
    invest_total = 0

    for ticker, info in portefeuille.items():
        d = get_indicateurs(ticker)
        if d:
            valeur = d["prix"] * info["quantite"]
            invest = info["prix_achat"] * info["quantite"]

            valeur_totale += valeur
            invest_total += invest

            pct = ((d["prix"] - info["prix_achat"]) / info["prix_achat"]) * 100

            if d["rsi"] > 70 and d["macd"] < d["signal"]:
                reco = "🔴 VENDRE"
            elif d["rsi"] < 30:
                reco = "🟢 ACHETER"
            else:
                reco = "⚪ CONSERVER"

            emoji = "🟢" if valeur > invest else "🔴"

            lignes += f"{emoji} {info['nom']} {d['prix']:.2f}€ ({pct:+.1f}%) -> {reco}\n"

    pv = valeur_totale - invest_total
    pct_total = (pv / invest_total) * 100

    # ===== IA =====
    prompt = f"""
Analyse rapide bourse (4 lignes max)

MARCHES:
{rapport_indices}

PORTFEUILLE:
{lignes}

Donne:
- tendance
- meilleure action
- risque principal
- conseil simple
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    ia = response.choices[0].message.content

    heure = datetime.now().strftime("%d/%m %H:%M")

    contenu = f"""
{heure} | {pv:+.0f}€ ({pct_total:+.1f}%)

MARCHES:
{rapport_indices}

ACTIONS:
{lignes}

IA:
{ia}
"""

    print(contenu)

    envoyer_email(f"BOT BOURSE {heure}", contenu)


# ===== EXECUTION (IMPORTANT POUR RENDER) =====
if __name__ == "__main__":
    analyser()"
NEWS_KEY = "TON_NEWS_KEY"

GMAIL_ADDRESS = "TON_EMAIL@gmail.com"
GMAIL_APP_PASSWORD = "TON_APP_PASSWORD"
EMAIL_DESTINATAIRE = "TON_EMAIL@gmail.com"

client = Groq(api_key=GROQ_KEY)

# ===== PORTEFEUILLE =====
portefeuille = {
    "NXI.PA": {"nom": "Nexity", "quantite": 2784, "prix_achat": 8.798},
    "SOI.PA": {"nom": "Soitec", "quantite": 149, "prix_achat": 162.359},
    "STMPA.PA": {"nom": "STMicroelectronics", "quantite": 451, "prix_achat": 54.338},
    "VLA.PA": {"nom": "Valneva", "quantite": 9402, "prix_achat": 2.585},
}

indices = {
    "^FCHI": "CAC 40",
    "^IXIC": "Nasdaq",
    "^GSPC": "S&P 500",
    "^STOXX50E": "Euro Stoxx 50",
}

# ===== DONNÉES =====
def get_indicateurs(ticker):
    try:
        data = yf.Ticker(ticker).history(period="6mo", interval="1d", auto_adjust=True)

        if data.empty or len(data) < 20:
            return None

        data["RSI"] = ta.rsi(data["Close"], length=14)
        macd = ta.macd(data["Close"])

        data["MACD"] = macd["MACD_12_26_9"]
        data["Signal"] = macd["MACDs_12_26_9"]
        data["MM20"] = ta.sma(data["Close"], length=20)
        data["MM50"] = ta.sma(data["Close"], length=50)

        prix = float(data["Close"].iloc[-1])
        variation = float(((data["Close"].iloc[-1] - data["Close"].iloc[-2]) / data["Close"].iloc[-2]) * 100)

        return {
            "prix": prix,
            "variation": variation,
            "rsi": float(data["RSI"].iloc[-1]),
            "macd": float(data["MACD"].iloc[-1]),
            "signal": float(data["Signal"].iloc[-1]),
        }

    except:
        return None


# ===== EMAIL =====
def envoyer_email(sujet, contenu):
    try:
        msg = MIMEMultipart()
        msg["From"] = GMAIL_ADDRESS
        msg["To"] = EMAIL_DESTINATAIRE
        msg["Subject"] = sujet
        msg.attach(MIMEText(contenu, "plain", "utf-8"))

        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
        server.sendmail(GMAIL_ADDRESS, EMAIL_DESTINATAIRE, msg.as_string())
        server.quit()

        print("Email envoyé")

    except Exception as e:
        print("Erreur email:", e)


# ===== ANALYSE =====
def analyser():

    print(f"\nAnalyse en cours... {datetime.now().strftime('%d/%m/%Y %H:%M')}")

    rapport_indices = ""
    for ticker, nom in indices.items():
        d = get_indicateurs(ticker)
        if d:
            emoji = "🟢" if d["variation"] > 0 else "🔴"
            rapport_indices += f"{emoji} {nom}: {d['variation']:+.2f}%\n"

    lignes = ""
    valeur_totale = 0
    invest_total = 0

    for ticker, info in portefeuille.items():
        d = get_indicateurs(ticker)
        if d:
            valeur = d["prix"] * info["quantite"]
            invest = info["prix_achat"] * info["quantite"]

            valeur_totale += valeur
            invest_total += invest

            pct = ((d["prix"] - info["prix_achat"]) / info["prix_achat"]) * 100

            if d["rsi"] > 70 and d["macd"] < d["signal"]:
                reco = "🔴 VENDRE"
            elif d["rsi"] < 30:
                reco = "🟢 ACHETER"
            else:
                reco = "⚪ CONSERVER"

            emoji = "🟢" if valeur > invest else "🔴"

            lignes += f"{emoji} {info['nom']} {d['prix']:.2f}€ ({pct:+.1f}%) -> {reco}\n"

    pv = valeur_totale - invest_total
    pct_total = (pv / invest_total) * 100

    # ===== IA =====
    prompt = f"""
Analyse rapide bourse (4 lignes max)

MARCHES:
{rapport_indices}

PORTFEUILLE:
{lignes}

Donne:
- tendance
- meilleure action
- risque principal
- conseil simple
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    ia = response.choices[0].message.content

    heure = datetime.now().strftime("%d/%m %H:%M")

    contenu = f"""
{heure} | {pv:+.0f}€ ({pct_total:+.1f}%)

MARCHES:
{rapport_indices}

ACTIONS:
{lignes}

IA:
{ia}
"""

    print(contenu)

    envoyer_email(f"BOT BOURSE {heure}", contenu)


# ===== EXECUTION (IMPORTANT POUR RENDER) =====
if __name__ == "__main__":
    analyser()