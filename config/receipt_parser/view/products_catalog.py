from django.db.models import Count, QuerySet, Sum, FloatField, F, Prefetch
from django.shortcuts import render

from receipt_parser.models import StoreNames, Stores, Receipt, ReceiptItems, Items
from receipt_parser.services.receipts.dashboard_services import get_date_ranges_for_calendar_chart, \
    get_calendar_spending_data_by_item


def products_catalog_page(request):
    """
    Retrieve all registered stores, with count of related receipts for each store.

    Parameters:

    Returns:
        HTML template containing all registered stores
    """
    store_names_list: list[StoreNames]
    stores_list: list[Stores]

    stores_list = Stores.objects.annotate(
        receipt_count=Count(
            "rel_stores_id_fk",
            distinct=True,
        ),
        product_count=Count(
            "rel_stores_id_fk__rel_receipt_id_fk__item_id_fk",
            distinct=True,
        ),
    )

    context: dict = {
        "page_name": "products_catalog",
        "stores_list": stores_list,
    }

    return render(request, 'products_catalog.html', context)


def get_store_data_and_associated_products(request, store_id):
    """
    Retrieve store information and associated products.

    Returns the store details, receipt count, and a list
    of products associated with the selected store.

    Parameters:
        store_id: Primary key of the requested store.

    Returns:
        HTML fragment containing store information and products.
    """
    store: Stores = Stores.objects.annotate(
        receipt_count=Count(
            "rel_stores_id_fk",
            distinct=True,
        ),
        product_count=Count(
            "rel_stores_id_fk__rel_receipt_id_fk",
            distinct=True,
        ),
    ).get(store_id=store_id)

    related_receipts: QuerySet[Receipt] = Receipt.objects.filter(store_id_fk_id=store_id)

    related_items = (
        Items.objects
        .filter(
            rel_items_id_fk__receipt_id_fk__store_id_fk_id=store_id
        )
        .annotate(
            total_quantity=Sum(
                "rel_items_id_fk__quantity"
            ),
            total_spent=Sum(
                F("rel_items_id_fk__quantity")
                * F("item_price"),
                output_field=FloatField(),
            ),
        )
        .order_by("item_name")
    )

    context: dict = {
        "store": store,
        "related_receipts": related_receipts,
        "related_items": related_items,
    }

    return render(request,
                  'components/products_catalog/store_related_products_and_receipts.html',
                  context)


def get_product_overview(request, product_id):
    """
    Retrieve detailed overview of a specific item.

    Returns data needed for product overview modal.
    Returned data contains:
        - Number of times this specific item appeared in receipts.
        - Dates of receipts in which this specific item appeared used by
        intractable calendar (simillar to the one in dashboard page).

    This data is used by product overview modal.

    Parameters:
        product_id: Item's primary key

    Returns:
        HTML fragment containing store information and products.
    """
    related_item = (
        Items.objects
        .annotate(
            total_quantity=Sum("rel_items_id_fk__quantity"),
            total_spent=Sum(
                F("rel_items_id_fk__quantity") * F("item_price"),
                output_field=FloatField(),
            ),
        )
        .prefetch_related(
            Prefetch(
                "rel_items_id_fk",
                queryset=ReceiptItems.objects
                .select_related("receipt_id_fk")
                .order_by("-receipt_id_fk__receipt_datetime"),
                to_attr="receipt_items",
            )
        )
        .get(item_id=product_id)
    )

    receipts = [
        receipt_item.receipt_id_fk
        for receipt_item in related_item.receipt_items
    ]

    most_recent_receipt = (
        related_item.receipt_items[0]
        if related_item.receipt_items else None
    ).receipt_id_fk

    oldest_receipt = (
        related_item.receipt_items[-1]
        if related_item.receipt_items else None
    ).receipt_id_fk

    related_stores = {
        receipt_item.receipt_id_fk.store_id_fk
        for receipt_item in related_item.receipt_items
    }

    date_ranges = get_date_ranges_for_calendar_chart(most_recent_receipt, oldest_receipt)

    calendar_spending_data, receipt_lookup = get_calendar_spending_data_by_item(related_item)

    # print(f"calendar_spending_data => {calendar_spending_data}")
    # print(f"receipt_lookup => {receipt_lookup}")

    context: dict = {
        "related_item": related_item,
        "related_receipts": receipts,
        "related_stores": related_stores,
        "date_ranges": date_ranges,
        "calendar_spending_data": calendar_spending_data,
        "receipt_lookup": receipt_lookup,
    }

    return render(request, 'components/products_catalog/product_overview_page.html', context)
