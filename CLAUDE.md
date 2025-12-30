# CLAUDE Usage Instructions

This document provides instructions for using Claude Code to generate code for the Evolution of Todo project.

## Workflow

The Evolution of Todo project follows a strict spec-driven development workflow:

1. Write specification
2. Generate plan from specification
3. Break plan into atomic tasks
4. Generate code via LLM from individual task specifications
5. Never write code manually

## Best Practices

- Always generate code from individual task specifications
- Follow the architecture outlined in the plan
- Maintain clean, readable code with type hints and docstrings
- Implement proper error handling
- Ensure code is evolvable for future phases

## Code Generation Guidelines

When generating code for this project:

- Use only Python 3.13+ standard library modules
- Follow the layered architecture (CLI, Service, Models)
- Implement dependency injection for testability
- Use dataclasses for data models
- Include comprehensive type hints and docstrings
- Implement proper exception handling
- Write clean, readable code with meaningful names

## Architecture Compliance

All generated code must comply with the project constitution and plan:

- Maintain clean separation of concerns
- Support future evolution to persistence layers
- Follow single responsibility principle
- Implement proper error handling
- Include comprehensive documentation