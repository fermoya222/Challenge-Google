output "vm_names" {
  value = module.vm.*.name
  description = "Nombres de las VMs creadas"
}

output "hostonly_network_name" {
  value = module.network.name
  description = "Nombre de la red host-only creada"
}
