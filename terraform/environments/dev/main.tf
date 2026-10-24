module "resource_group" {
  source = "../../modules/resource-group"

  name     = "rg-aiops-dev"
  location = "westeurope"

  tags = {
    Project     = "Azure-Hybrid-Agentic-AIOps"
    Environment = "dev"
    ManagedBy   = "Terraform"
  }
}
