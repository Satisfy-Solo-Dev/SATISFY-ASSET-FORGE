
# SATISFY ASSET FORGE
## System Architecture

**Purpose:** AI-powered 3D asset creation platform.
**Target:** Tablet-first, then desktop.
**Initial export:** GLB (glTF 2.0).

## Core Features

1. Text-to-3D
2. Image-to-3D
3. Interactive 3D Workspace
4. AI Model Processing
5. Component Separation
6. Modular GLB Export

## System Modules

- Web Workspace
- API Backend
- AI Orchestrator
- Text-to-3D Pipeline
- Image-to-3D Pipeline
- 3D Processing Engine
- Modular Export Engine

## Architecture Rules

- Use replaceable AI model providers.
- Use asynchronous generation jobs.
- Every job must have a unique ID and status.
- Validate generated 3D files before completion.
- Keep API credentials on the server.
- Separate frontend and backend.
- GLB is the first supported export format.

## Development Milestones

1. Foundation
2. API Backend
3. AI Orchestrator
4. Model Provider Integration
5. Generation Pipeline
6. 3D Processing
7. Modular Export
8. Workspace Integration

## Production Requirements

- Persistent job storage
- Background task queue
- Authentication
- Rate limiting
- Upload validation
- Error monitoring

## Model License Policy

Check model code, weights, dependencies, and commercial-use permissions before integration.

## Current Status

Fresh repository initialized.
Implementation not started.

