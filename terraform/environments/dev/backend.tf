terraform {
  backend "azurerm" {
    resource_group_name  = "rg-aiops-tfstate"
    storage_account_name = "staiopstf897100"
    container_name       = "tfstate"
    key                  = "dev.terraform.tfstate"

    use_azuread_auth = true
    use_cli          = true
  }
}
