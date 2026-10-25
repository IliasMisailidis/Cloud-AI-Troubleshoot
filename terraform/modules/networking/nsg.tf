resource "azurerm_network_security_group" "this" {
  for_each = var.subnets

  name                = "nsg-${trimprefix(each.key, "snet-")}"
  location            = var.location
  resource_group_name = var.resource_group_name

  tags = var.tags
}

resource "azurerm_subnet_network_security_group_association" "this" {
  for_each = var.subnets

  subnet_id = azurerm_subnet.this[each.key].id
  network_security_group_id = azurerm_network_security_group.this[each.key].id
}

resource "azurerm_network_security_rule" "deny_vnet_inbound" {
  for_each = var.subnets

  name                        = "Deny-All-Inbound"
  priority                    = 4000
  direction                   = "Inbound"
  access                      = "Deny"
  protocol                    = "*"
  source_port_range           = "*"
  destination_port_range      = "*"
  source_address_prefix       = "*"
  destination_address_prefix  = "*"

  resource_group_name         = var.resource_group_name
  network_security_group_name = azurerm_network_security_group.this[each.key].name
}

resource "azurerm_network_security_rule" "allow_telemetry_inbound" {
  name                        = "Allow-Telemetry-Inbound"
  priority                    = 200
  direction                   = "Inbound"
  access                      = "Allow"
  protocol                    = "Tcp"

  source_port_range           = "*"
  destination_port_range      = "4317"
  source_address_prefixes     = [
    var.subnets["snet-servers-dev"],
    var.subnets["snet-clients-dev"]
  ]
  destination_address_prefix  = var.subnets["snet-monitoring-dev"]

  resource_group_name         = var.resource_group_name
  network_security_group_name = azurerm_network_security_group.this["snet-monitoring-dev"].name
}
resource "azurerm_network_security_rule" "deny_all_outbound" {
  for_each = var.subnets

  name                        = "Deny-All-Outbound"
  priority                    = 4096
  direction                   = "Outbound"
  access                      = "Deny"
  protocol                    = "*"

  source_port_range           = "*"
  destination_port_range      = "*"
  source_address_prefix       = "*"
  destination_address_prefix  = "*"

  resource_group_name         = var.resource_group_name
  network_security_group_name = azurerm_network_security_group.this[each.key].name
}
resource "azurerm_network_security_rule" "allow_azure_dns_outbound" {
  for_each = var.subnets

  name                       = "Allow-Azure-DNS-Outbound"
  priority                   = 200
  direction                  = "Outbound"
  access                     = "Allow"
  protocol                   = "*"
  source_port_range          = "*"
  destination_port_ranges    = ["53"]
  source_address_prefix      = each.value
  destination_address_prefix = "168.63.129.16"

  resource_group_name         = var.resource_group_name
  network_security_group_name = azurerm_network_security_group.this[each.key].name
}
resource "azurerm_network_security_rule" "allow_telemetry_outbound" {
  for_each = {
    for name, cidr in var.subnets :
    name => cidr if name != "snet-monitoring-dev"
  }

  name                       = "Allow-Telemetry-Outbound"
  priority                   = 210
  direction                  = "Outbound"
  access                     = "Allow"
  protocol                   = "Tcp"
  source_port_range          = "*"
  destination_port_range     = "4317"
  source_address_prefix      = each.value
  destination_address_prefix = var.subnets["snet-monitoring-dev"]

  resource_group_name         = var.resource_group_name
  network_security_group_name = azurerm_network_security_group.this[each.key].name
}
resource "azurerm_network_security_rule" "allow_azure_monitor_outbound" {
  for_each = var.subnets

  name                       = "Allow-AzureMonitor-Outbound"
  priority                   = 220
  direction                  = "Outbound"
  access                     = "Allow"
  protocol                   = "Tcp"

  source_port_range          = "*"
  destination_port_range     = "443"
  source_address_prefix      = each.value
  destination_address_prefix = "AzureMonitor"

  resource_group_name         = var.resource_group_name
  network_security_group_name = azurerm_network_security_group.this[each.key].name
}