from django.shortcuts import render
from part.models import part
from machine.models import machine
from worker.models import worker
from production_order.models import production_order
from django.db.models import Sum,F

def dashboard_view(request):

    total_parts = part.objects.count()
    total_machines = machine.objects.count()
    total_workers = worker.objects.count()
    total_production_orders = production_order.objects.count()
    total_production_cost = production_order.objects.aggregate(
    total = Sum(F('quantity') * F('part__unit_cost'))
)['total'] or 0

    # Simple progress demo
    production_percentage = 60

    context = {
        "total_parts": total_parts,
        "total_machines": total_machines,
        "total_workers": total_workers,
        "total_production_orders": total_production_orders,
        "production_percentage": production_percentage,
        "recent_orders": production_order.objects.all()[:5],
        'total_production_cost': total_production_cost,

    }

    return render(request, "dashboard/dashboard_view.html", context)
