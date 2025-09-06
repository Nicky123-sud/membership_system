# members/tests.py
from django.test import TestCase
from .models import Member, Delivery
from datetime import date
from decimal import Decimal

class MemberModelTest(TestCase):
    def test_membership_id_generated_and_unique(self):
        m = Member.objects.create(full_name="Alice Example", national_id="NID12345", email="alice@example.com")
        self.assertIsNotNone(m.membership_id)
        self.assertTrue(m.membership_id.startswith("MEM-"))
        # create second member and ensure different membership_id
        m2 = Member.objects.create(full_name="Bob Test", national_id="NID54321", email="bob@example.com")
        self.assertNotEqual(m.membership_id, m2.membership_id)

    def test_total_quantity(self):
        m = Member.objects.create(full_name="Seller", national_id="NID0001", email="seller@example.com")
        Delivery.objects.create(member=m, quantity=Decimal("10.50"), delivery_date=date.today())
        Delivery.objects.create(member=m, quantity=Decimal("5.25"), delivery_date=date.today())
        self.assertEqual(m.total_quantity(), Decimal("15.75"))
