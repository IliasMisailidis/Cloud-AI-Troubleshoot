variable "resource_group_name" {
  description = "Resource Group containing the network"
  type        = string
}

variable "location" {
  description = "Azure region for network resources"
  type        = string
}

variable "vnet_name" {
  description = "Virtual Network name"
  type        = string
}

variable "address_space" {
  description = "Virtual Network address space"
  type        = list(string)
}

variable "subnets" {
  description = "Subnet names and address prefixes"
  type        = map(string)
}

variable "tags" {
  description = "Common Azure resource tags"
  type        = map(string)
  default     = {}
}