terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 2.15"
    }
  }
}

resource "docker_network" "k8s_network" {
  name = "k8s-net"
  driver = "bridge"
  ipam_config {
    subnet = "172.25.0.0/16" # Usamos un rango diferente para evitar posibles conflictos
  }
}

output "name" {
  value = docker_network.k8s_network.name
}