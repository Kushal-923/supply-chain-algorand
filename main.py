import json
from pathlib import Path
from algokit_utils import AlgorandClient, AppFactory, AppClientMethodCallParams
from algokit_utils.applications.app_factory import AppFactoryParams
from algokit_utils.transactions.transaction_composer import PaymentParams
from algokit_utils.models.amount import AlgoAmount
from ai_detector import detect_anomalies

def run_integration():
    print("🤖 AI Agent: Scanning telemetry for supply chain risks...")
    
    # 1. Run the AI Brain - This defines 'alerts' locally
    alerts = detect_anomalies("shipping_telemetry.csv")
    if not alerts:
        print("✅ No risks detected.")
        return

    # 2. Setup Algorand Client
    algorand = AlgorandClient.default_localnet()
    admin_account = algorand.account.localnet_dispenser()
    print(f"🔗 Connected to Algorand. Agent Wallet: {admin_account.address[:8]}...")

    # 3. Load the Artifact (Updated Path from your compile output)
    artifact_path = Path("blockchain/smart_contracts/artifacts/hello_world/SupplyChainRiskMonitor.arc56.json")
    with open(artifact_path, "r") as f:
        app_spec_json = f.read()

    # 4. Use AppFactory to deploy
    print("\n🚀 Deploying/Connecting Smart Contract...")
    factory = AppFactory(AppFactoryParams(
        algorand=algorand,
        app_spec=app_spec_json,
        default_sender=admin_account.address,
        default_signer=admin_account.signer,
    ))
    
    app_client, deploy_result = factory.deploy(on_schema_break="append", on_update="update")
    print(f"✅ Contract is live! App ID: {app_client.app_id}")

    # 5. Log AI alerts with the 1 Algo Penalty
    print(f"\n✍️ Writing {min(5, len(alerts))} AI alerts to the ledger...")
    for alert in alerts[:5]:
        print(f"Logging shipment {alert['shipment_id']} (1 Algo Deposit)...")
        try:
            # Create the required payment transaction (correct API)
            payment = algorand.create_transaction.payment(PaymentParams(
                sender=admin_account.address,
                signer=admin_account.signer,
                receiver=app_client.app_address,
                amount=AlgoAmount.from_micro_algo(1_000_000),
            ))

            # Call with the payment as the first argument
            app_client.send.call(AppClientMethodCallParams(
                method="log_risk_alert",
                args=[payment, alert["shipment_id"], alert["risk_type"], alert["details"]]
            ) )
            print(f"   -> ✅ Success! Transaction Confirmed.")
        except Exception as e:
            print(f"   -> ❌ Failed to log: {e}")
    
    print("\n🎉 Mission Accomplished!")

if __name__ == "__main__":
    run_integration()