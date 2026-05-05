def compute_kpis(sales):
    total_revenue = sum(s.quantity * s.price for s in sales)
    total_sales = len(sales)

    return {
        "total_revenue": total_revenue,
        "total_sales": total_sales
    }