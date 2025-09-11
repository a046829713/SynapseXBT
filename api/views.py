import json
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt

# 由於 backtester.py 和 config/ 已移入 api app，我們使用相對路徑導入
# 假設 strategy.py 也已移入 api app
try:
    from .backtester import PortfolioManagement, BackTester
except ImportError as e:
    # 提供更詳細的錯誤訊息，方便除錯
    raise ImportError(f"Could not import from .backtester. Ensure backtester.py, config/ and strategy.py are in the 'api' app directory. Original error: {e}")


@csrf_exempt # 為了方便測試，暫時禁用CSRF保護。在生產環境中，應使用更安全的驗證方式。
@require_POST
def run_backtest_view(request):
    """
    一個 Django view，用於透過 POST 請求執行交易回測。
    預期的 JSON body 格式:
    {
        "symbols": ["BNBUSDT", "BTCUSDT"],
        "capital": 15000.0,
        "leverage": 4.0
    }
    """
    try:
        data = json.loads(request.body)
        symbols = data.get('symbols')
        capital = float(data.get('capital', 15000.0))
        leverage = float(data.get('leverage', 4.0))

        if not symbols or not isinstance(symbols, list):
            return HttpResponseBadRequest("'symbols' is required and must be a list.")

        manager = PortfolioManagement(symbols=symbols, capital=capital, leverage=leverage, formal=False)
        bt = BackTester(manager=manager)
        report_data = bt.generate_report()

        return JsonResponse({'status': 'success', 'data': report_data})
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
        return HttpResponseBadRequest(f"Invalid request body or parameters: {e}")
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)