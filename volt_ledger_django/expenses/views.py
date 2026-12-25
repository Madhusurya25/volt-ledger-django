from datetime import date
from decimal import Decimal
from django.contrib import messages
from django.db.models import Sum, Count, Max, Avg, F, Window
from django.db.models.functions import Rank
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .forms import ExpenseForm
from .models import Category, Expense


def selected_month(request):
    raw = request.GET.get('month', '')
    try:
        parsed = date.fromisoformat(raw + '-01')
        if parsed.year < 1900:
            raise ValueError
    except ValueError:
        parsed = timezone.localdate().replace(day=1)
    return parsed.strftime('%Y-%m'), parsed


def month_bounds(first):
    if first.month == 12:
        return first, date(first.year + 1, 1, 1)
    return first, date(first.year, first.month + 1, 1)


def dashboard(request):
    month, first = selected_month(request)
    start, end = month_bounds(first)
    expenses = Expense.objects.filter(spent_on__gte=start, spent_on__lt=end).select_related('category')
    totals = expenses.aggregate(total=Sum('amount'), entries=Count('id'), biggest=Max('amount'))
    total = totals['total'] or Decimal('0.00')

    category_rows = list(Category.objects.filter(
    expenses__spent_on__gte=start,
    expenses__spent_on__lt=end
).annotate(
    total=Sum('expenses__amount'),
    entries=Count('expenses')
).order_by('-total', 'name'))
    for index, row in enumerate(category_rows, 1):
        row.rank = index
        row.percent = round(float(row.total / total * 100), 1) if total else 0

    unusual = []
    for item in expenses.order_by('-amount')[:100]:
        average = Expense.objects.filter(category=item.category).aggregate(avg=Avg('amount'))['avg']
        if average and item.amount > average:
            unusual.append(item)
        if len(unusual) == 4:
            break

    monthly = list(Expense.objects.values('spent_on__year', 'spent_on__month')
        .annotate(total=Sum('amount')).order_by('-spent_on__year', '-spent_on__month')[:6])
    monthly.reverse()
    previous = None
    for row in monthly:
        row['label'] = date(row['spent_on__year'], row['spent_on__month'], 1).strftime('%b %Y')
        row['diff'] = row['total'] - previous if previous is not None else None
        previous = row['total']
    max_month = max((float(row['total']) for row in monthly), default=1) or 1
    for row in monthly:
        row['percent'] = float(row['total']) / max_month * 100

    form = ExpenseForm(initial={'spent_on': timezone.localdate()})
    return render(request, 'expenses/dashboard.html', {
        'month': month, 'totals': totals, 'total': total, 'category_rows': category_rows,
        'unusual': unusual, 'monthly': monthly, 'form': form, 'today': timezone.localdate(),
        'recent': expenses.order_by('-spent_on', '-id')[:5],
    })


def add_expense(request):
    if request.method != 'POST':
        return redirect('dashboard')
    form = ExpenseForm(request.POST)
    if form.is_valid():
        saved = form.save()
        messages.success(request, 'Expense added to your ledger.')
        return redirect(f"/?month={saved.spent_on.strftime('%Y-%m')}")
    messages.error(request, 'Please check the expense details and try again.')
    return redirect('dashboard')


def history(request):
    month, first = selected_month(request)
    start, end = month_bounds(first)
    rows = Expense.objects.filter(spent_on__gte=start, spent_on__lt=end).select_related('category')
    category_id = request.GET.get('category', '')
    if category_id.isdigit():
        rows = rows.filter(category_id=int(category_id))
    total = rows.aggregate(total=Sum('amount'))['total'] or Decimal('0.00')
    return render(request, 'expenses/history.html', {
        'month': month, 'rows': rows, 'total': total, 'categories': Category.objects.all(),
        'selected_category': category_id,
    })


def delete_expense(request, pk):
    if request.method == 'POST':
        expense = get_object_or_404(Expense, pk=pk)
        expense.delete()
        messages.success(request, 'Expense deleted.')
    return redirect(f"/history/?month={request.POST.get('month', timezone.localdate().strftime('%Y-%m'))}")
