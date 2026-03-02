import json
from pathlib import Path
from algokit_utils import AlgorandClient

def test_deploy():
    algorand = AlgorandClient.default_localnet()
    admin_account = algorand.account.localnet_dispenser()
    
    artifact_path = Path("blockchain/smart_contracts/artifacts/hello_world/SupplyChainRiskMonitor.arc56.json")
    with open(artifact_path, "r") as f:
        app_spec_json = f.read()

    factory = algorand.client.get_app_factory(
        app_spec=app_spec_json,
        default_sender=admin_account.address,
    )

    app_client, result = factory.deploy()
    print("App ID:", app_client.app_id)

    from algokit_utils import AppClientMethodCallParams
    response = app_client.send.call(
        AppClientMethodCallParams(
            method="log_risk_alert",
            args=["shp-123", "drop", "test"]
        )
    )
    print("Response:", response.abi_return)

if __name__ == "__main__":
    test_deploy()
