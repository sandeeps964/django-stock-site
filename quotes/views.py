from django.shortcuts import render
import yfinance as yf

# Create your views here.
def home(request):

    symbol = request.GET.get("symbol")
    price = None

    if symbol:
        if not (symbol.endswith(".NS") or symbol.endswith(".BO")):
                symbol += ".NS" 
        
        stock = yf.Ticker(symbol)
        info = stock.info
        price = info.get('regularMarketPrice', "Price not found")
    

    return render(request, "quotes/home.html",{"price":price})

