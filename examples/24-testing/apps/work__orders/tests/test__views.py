import pytest

@pytest.mark.django_db
class TestKanbanView:

    def test_requires_login(self, client):
        response = client.get("/work-orders/kanban/")
        assert response.status_code == 302
        assert "/login/" in response["Location"]

    def test_authenticated_user_can_view_kanban(self, client, owner, shop):
        client.force_login(owner)
        response = client.get("/work-orders/kanban/")
        assert response.status_code == 200
        assert b"kanban" in response.content.lower()

    def test_kanban_only_shows_todays_orders(self, client, owner, shop, vehicle, customer):
        from apps.work_orders.tests.factories import WorkOrderFactory
        import datetime
        # Yesterday's order
        old_order = WorkOrderFactory(
            tenant=shop, customer=customer, vehicle=vehicle,
            created_at=datetime.datetime(2023, 1, 1, tzinfo=datetime.timezone.utc)
        )
        # Today's order
        today_order = WorkOrderFactory(tenant=shop, customer=customer, vehicle=vehicle)

        client.force_login(owner)
        response = client.get("/work-orders/kanban/")
        assert today_order.number.encode() in response.content
        assert old_order.number.encode() not in response.content
