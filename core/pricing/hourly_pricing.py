from .base_pricing import PricingStrategy
from datetime import datetime

class HourlyPricingStrategy(PricingStrategy):

    def calculate_amount(self, ticket):
        duration = datetime.now() - ticket.entry_time
        hours = duration.total_seconds() / 3600
        return round(max(20, hours * 50), 2)   # base 20 + 50/hr
