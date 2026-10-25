resource "azurerm_network_security_group" "this" {
  for_each = var.subnets

  name                = "nsg-${trimprefix(each.key, "snet-")}"
  location            = var.location
  resource_group_name = var.resource_group_name

  tags = var.tags
}