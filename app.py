#!/usr/bin/env python3
"""
Top-level Flask app launcher: delegates to `apps.app` when available.
If not present, starts a tiny health-check Flask app.
"""
import sys

def _run():
    try:
        from apps import app as project_app
        if hasattr(project_app, 'app'):
            project_app.app.run(host='0.0.0.0', port=5000)
            return
        if hasattr(project_app, 'main'):
            project_app.main()
            return
    except Exception:
        pass

    # Minimal fallback
    try:
        from flask import Flask, jsonify
        fallback = Flask('fallback_app')

        @fallback.route('/')
        def index():
            return "Fallback app: original apps/app.py not found"

        @fallback.route('/health')
        def health():
            return jsonify({'status': 'healthy', 'note': 'fallback'})

        fallback.run(host='0.0.0.0', port=5000)
    except Exception as e:
        print('Unable to start Flask fallback app:', e)

if __name__ == '__main__':
    _run()
