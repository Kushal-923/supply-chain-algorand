from algopy import ARC4Contract, String, UInt64, gtxn, arc4, Global

class SupplyChainRiskMonitor(ARC4Contract):
    def __init__(self) -> None:
        self.total_penalties = UInt64(0)

    @arc4.abimethod
    def log_risk_alert(
        self, 
        payment: gtxn.PaymentTransaction, 
        shipment_id: String, 
        risk_type: String, 
        details: String
    ) -> None:
        # Verify the deposit is exactly 1 Algo (1,000,000 microalgos)
        assert payment.amount == UInt64(1_000_000), "Deposit must be 1 Algo"
        assert payment.receiver == Global.current_application_address, "Payment must be to the contract"

        # Accumulate all deposits as penalties (logged immutably on-chain)
        self.total_penalties += payment.amount