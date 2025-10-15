terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 2.15"
    }
  }
}

variable "vm_name" {
  type = string
}

variable "vm_memory" {
  type    = number
  default = 2048
}

variable "vm_cpus" {
  type    = number
  default = 2
}

variable "network_name" {
  description = "Nombre de la red Docker a la que conectar el contenedor."
  type        = string
}

resource "docker_image" "node_image" {
  name = "ubuntu:20.04"
}

resource "docker_container" "k8s_node" {
  name  = var.vm_name
  image = docker_image.node_image.name
  
  command = ["/bin/bash", "-c", "while true; do sleep 10; done"] 

  networks = [var.network_name] 
}

output "name" {
  value = docker_container.k8s_node.name
}