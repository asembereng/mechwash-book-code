import pytest
from django.core.exceptions import ValidationError
from apps.work_orders.tests.factories import WorkOrderFactory
from apps.work_orders.services import WorkOrderService

@pytest.mark.django_db
class TestWorkOrderStatusMachine:

    def test_valid_transition_pending_to_checked_in(self, owner):
        order = WorkOrderFactory(status="pending")
        WorkOrderService.update_status(order, "checked_in", changed_by=owner)
        order.refresh_from_db()
        assert order.status == "checked_in"
        assert order.checked_in_at is not None

    def test_invalid_transition_raises_validation_error(self, owner):
        order = WorkOrderFactory(status="pending")
        with pytest.raises(ValidationError, match="Cannot move from 'pending' to 'paid'"):
            WorkOrderService.update_status(order, "paid", changed_by=owner)

    def test_status_log_created_on_transition(self, owner):
        order = WorkOrderFactory(status="pending")
        WorkOrderService.update_status(order, "checked_in", changed_by=owner)
        logs = order.status_logs.all()
        assert logs.count() == 1
        assert logs[0].from_status == "pending"
        assert logs[0].to_status == "checked_in"
        assert logs[0].changed_by == owner

    def test_terminal_state_cannot_be_exited(self, owner):
        order = WorkOrderFactory(status="paid")
        with pytest.raises(ValidationError):
            WorkOrderService.update_status(order, "pending", changed_by=owner)
