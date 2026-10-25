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

module "networking" {
  source = "../../modules/networking"

  resource_group_name = module.resource_group.name
  location            = "polandcentral"

  vnet_name     = "vnet-aiops-dev"
  address_space = ["10.20.0.0/16"]

  subnets = {
    "snet-monitoring-dev" = "10.20.1.0/24"
    "snet-servers-dev"    = "10.20.2.0/24"
    "snet-clients-dev"    = "10.20.3.0/24"
  }

  tags = {
    Project     = "Azure-Hybrid-Agentic-AIOps"
    Environment = "dev"
    ManagedBy   = "Terraform"
  }
}
module "monitoring" {
  source = "../../modules/monitoring"

  workspace_name      = "log-aiops-dev"
  resource_group_name = module.resource_group.name
  location            = "polandcentral"

  tags = {
    Project     = "Azure-Hybrid-Agentic-AIOps"
    Environment = "dev"
    ManagedBy   = "Terraform"
  }
}
