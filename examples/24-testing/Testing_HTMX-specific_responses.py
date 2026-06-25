@pytest.mark.django_db
class TestStatusUpdateHtmxView:

    def test_htmx_request_returns_fragment(self, client, owner, shop, vehicle, customer):
        from apps.work_orders.tests.factories import WorkOrderFactory
        order = WorkOrderFactory(
            tenant=shop, customer=customer, vehicle=vehicle, status="pending"
        )
        client.force_login(owner)

        response = client.post(
            f"/work-orders/{order.id}/status/",
            {"status": "checked_in"},
            HTTP_HX_REQUEST="true",    # Simulate an HTMX request header
        )
        assert response.status_code == 200
        # HTMX response should be a partial, not a full page
        assert b"<!DOCTYPE html>" not in response.content
        # Should contain the status badge with the new status
        assert b"checked_in" in response.content or b"Checked In" in response.content
