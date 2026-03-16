# Evidence Map Knowledge Graph

This project demonstrates a simple prototype of an **Evidence Mapping System** using a Knowledge Graph.  
The system extracts engineering claims and supporting evidence from technical documents and links them in a graph structure.

## Features

- Document parsing
- Entity extraction (Claims, Tests, Components, Suppliers)
- Knowledge graph creation
- Graph visualization
- Basic queries

## Example Knowledge Graph

Claim → supported_by → Test  
Test → performed_on → Component  
Component → supplied_by → Supplier

## Project Structure

data/ – example technical documents  
src/ – Python scripts for extraction and graph building  

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/evidence-map-kg
cd evidence-map-kg