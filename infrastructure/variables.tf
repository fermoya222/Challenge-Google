variable "vm_count" {
  description = "Cantidad de nodos a crear"
  type        = number
  default     = 3
}

variable "vm_memory" {
  description = "Memoria para cada VM (MB)"
  type        = number
  default     = 2048
}

variable "vm_cpus" {
  description = "CPUs por VM"
  type        = number
  default     = 2
}
