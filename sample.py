
from rich import print

from derive_client.data_types import Environment, InstrumentType, UnderlyingCurrency, OrderSide
from derive_client.derive import DeriveClient

TEST_WALLET = "0x8772185a1516f0d61fC1c2524926BfC69F95d698"
TEST_PRIVATE_KEY = "0x2ae8be44db8a590d20bffbe3b6872df9b569147d3bf6801a35a28281a4816bbd"

def main():
    """
    Demonstrate fetching instruments from the derive client.
    """

    client = DeriveClient(
        wallet=TEST_WALLET,
        private_key=TEST_PRIVATE_KEY,
        env=Environment.TEST,
    )

    currency = UnderlyingCurrency.BTC
    for instrument_type in [InstrumentType.OPTION, InstrumentType.PERP]:
        print(f"Fetching instruments for {currency} {instrument_type}")
        instruments = client.fetch_instruments(instrument_type=instrument_type, currency=currency)
        print(instruments)

    print("Fetching all positions")
    positions = client.get_positions()
    print(positions)

    print("Creating position for ETH PERP")
    order = client.create_order(
        instrument_name="ETH-PERP",
        side=OrderSide.BUY,
        amount=1,
        price=4560,
    )
    print(order)

if __name__ == "__main__":
    main()