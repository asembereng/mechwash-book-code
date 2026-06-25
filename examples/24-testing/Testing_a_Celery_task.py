@pytest.mark.django_db
class TestSendVehicleReadySms:

    def test_sms_sent_when_vehicle_ready(self, shop, customer, vehicle, mocker):
        from apps.notifications.tasks import send_vehicle_ready_sms
        from apps.work_orders.tests.factories import WorkOrderFactory

        order = WorkOrderFactory(
            tenant=shop, customer=customer, vehicle=vehicle, status="ready"
        )
        mock_send = mocker.patch("apps.notifications.sms.send_sms", return_value="SM123")

        send_vehicle_ready_sms(str(order.id))   # ALWAYS_EAGER: runs synchronously

        mock_send.assert_called_once()
        call_args = mock_send.call_args
        assert call_args[1]["to_phone"] == customer.phone_normalized

    def test_sms_not_sent_when_opted_out(self, shop, customer, vehicle, mocker):
        from apps.notifications.tasks import send_vehicle_ready_sms
        from apps.work_orders.tests.factories import WorkOrderFactory

        customer.sms_opt_out = True
        customer.save()
        order = WorkOrderFactory(tenant=shop, customer=customer, vehicle=vehicle)
        mock_send = mocker.patch("apps.notifications.sms.send_sms")

        send_vehicle_ready_sms(str(order.id))
        mock_send.assert_not_called()
