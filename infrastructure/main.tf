terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 2.15"
    }
  }

  backend "local" {
    path = "terraform.tfstate"
  }
}

provider "docker" {}

module "network" {
  source = "./modules/network"
}

module "vm" {
  source  = "./modules/vm"
  count   = var.vm_count
  vm_name = "k8s-node-${count.index + 1}"
  
  # Pasa la salida de 'network' como variable de entrada a 'vm'
  network_name = module.network.name 
}