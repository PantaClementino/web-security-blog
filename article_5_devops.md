# DevOps Automation: Docker, CI/CD, and Monitoring

DevOps is the bridge between development and operations. Automation is at its core, enabling faster deployments, better reliability, and improved collaboration. This guide covers essential DevOps practices with practical examples.

## Docker Containerization

### Basic Dockerfile

```dockerfile
# Use official Python runtime as base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements first (for better caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Run the application
CMD ["python", "app.py"]
```

### Multi-Stage Build

```dockerfile
# Build stage
FROM python:3.11-slim as builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# Runtime stage
FROM python:3.11-slim

WORKDIR /app

# Copy installed packages from builder
COPY --from=builder /root/.local /root/.local

# Copy application code
COPY . .

# Update PATH
ENV PATH=/root/.local/bin:$PATH

CMD ["python", "app.py"]
```

### Docker Compose for Development

```yaml
# docker-compose.yml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - .:/app
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/app
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - db
      - redis

  db:
    image: postgres:15
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
      - POSTGRES_DB=app
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

volumes:
  postgres_data:
```

### Docker Management Script

```python
#!/usr/bin/env python3
"""Docker management utilities"""

import subprocess
import json
from typing import List, Dict

class DockerManager:
    def __init__(self):
        self.docker_cmd = 'docker'
    
    def run_command(self, command: List[str]) -> Dict:
        """Run docker command and return result"""
        try:
            result = subprocess.run(
                [self.docker_cmd] + command,
                capture_output=True,
                text=True,
                check=True
            )
            return {
                'success': True,
                'output': result.stdout,
                'error': None
            }
        except subprocess.CalledProcessError as e:
            return {
                'success': False,
                'output': None,
                'error': e.stderr
            }
    
    def list_containers(self, all: bool = False) -> List[Dict]:
        """List Docker containers"""
        cmd = ['ps', '--format', '{{json .}}']
        if all:
            cmd.insert(1, '-a')
        
        result = self.run_command(cmd)
        
        if result['success']:
            containers = []
            for line in result['output'].strip().split('\n'):
                if line:
                    containers.append(json.loads(line))
            return containers
        return []
    
    def list_images(self) -> List[Dict]:
        """List Docker images"""
        result = self.run_command(['images', '--format', '{{json .}}'])
        
        if result['success']:
            images = []
            for line in result['output'].strip().split('\n'):
                if line:
                    images.append(json.loads(line))
            return images
        return []
    
    def build_image(self, tag: str, dockerfile: str = 'Dockerfile') -> bool:
        """Build Docker image"""
        result = self.run_command([
            'build',
            '-t', tag,
            '-f', dockerfile,
            '.'
        ])
        return result['success']
    
    def run_container(self, image: str, name: str = None, ports: Dict[str, str] = None) -> bool:
        """Run Docker container"""
        cmd = ['run', '-d']
        
        if name:
            cmd.extend(['--name', name])
        
        if ports:
            for host_port, container_port in ports.items():
                cmd.extend(['-p', f'{host_port}:{container_port}'])
        
        cmd.append(image)
        
        result = self.run_command(cmd)
        return result['success']
    
    def stop_container(self, container_id: str) -> bool:
        """Stop Docker container"""
        result = self.run_command(['stop', container_id])
        return result['success']
    
    def remove_container(self, container_id: str, force: bool = False) -> bool:
        """Remove Docker container"""
        cmd = ['rm']
        if force:
            cmd.append('-f')
        cmd.append(container_id)
        
        result = self.run_command(cmd)
        return result['success']
    
    def get_container_logs(self, container_id: str, tail: int = 100) -> str:
        """Get container logs"""
        result = self.run_command(['logs', '--tail', str(tail), container_id])
        return result['output'] if result['success'] else None
    
    def get_container_stats(self, container_id: str) -> Dict:
        """Get container resource usage"""
        result = self.run_command([
            'stats',
            '--no-stream',
            '--format', '{{json .}}',
            container_id
        ])
        
        if result['success']:
            return json.loads(result['output'])
        return {}
    
    def cleanup(self, all: bool = False) -> Dict:
        """Clean up Docker resources"""
        results = {}
        
        # Remove stopped containers
        result = self.run_command(['container', 'prune', '-f'])
        results['containers'] = result['success']
        
        # Remove unused images
        if all:
            result = self.run_command(['image', 'prune', '-a', '-f'])
        else:
            result = self.run_command(['image', 'prune', '-f'])
        results['images'] = result['success']
        
        # Remove unused volumes
        result = self.run_command(['volume', 'prune', '-f'])
        results['volumes'] = result['success']
        
        # Remove unused networks
        result = self.run_command(['network', 'prune', '-f'])
        results['networks'] = result['success']
        
        return results

# Usage
docker = DockerManager()

# List running containers
containers = docker.list_containers()
print(f"Running containers: {len(containers)}")

# Get container stats
if containers:
    stats = docker.get_container_stats(containers[0]['ID'])
    print(f"CPU: {stats['CPUPerc']}, Memory: {stats['MemUsage']}")
```

## CI/CD Pipeline

### GitHub Actions Workflow

```yaml
# .github/workflows/ci.yml
name: CI/CD Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install pytest pytest-cov
    
    - name: Run tests
      run: |
        pytest --cov=app --cov-report=xml
    
    - name: Upload coverage
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml

  build:
    needs: test
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Docker Buildx
      uses: docker/setup-buildx-action@v2
    
    - name: Login to Docker Hub
      uses: docker/login-action@v2
      with:
        username: ${{ secrets.DOCKER_USERNAME }}
        password: ${{ secrets.DOCKER_PASSWORD }}
    
    - name: Build and push
      uses: docker/build-push-action@v4
      with:
        context: .
        push: true
        tags: |
          yourusername/app:latest
          yourusername/app:${{ github.sha }}

  deploy:
    needs: build
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - name: Deploy to production
      run: |
        # Your deployment script here
        echo "Deploying to production..."
```

### GitLab CI/CD Pipeline

```yaml
# .gitlab-ci.yml
stages:
  - test
  - build
  - deploy

variables:
  DOCKER_DRIVER: overlay2
  DOCKER_TLS_CERTDIR: "/certs"

services:
  - docker:dind

test:
  stage: test
  image: python:3.11
  script:
    - pip install -r requirements.txt
    - pip install pytest pytest-cov
    - pytest --cov=app --cov-report=xml
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage.xml

build:
  stage: build
  image: docker:latest
  script:
    - docker login -u $CI_REGISTRY_USER -p $CI_REGISTRY_PASSWORD $CI_REGISTRY
    - docker build -t $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA .
    - docker push $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA
  only:
    - main
    - develop

deploy-production:
  stage: deploy
  image: alpine:latest
  script:
    - apk add --no-cache curl
    - curl -X POST $DEPLOY_WEBHOOK
  only:
    - main
  when: manual
```

### Deployment Script

```python
#!/usr/bin/env python3
"""Deployment automation script"""

import subprocess
import requests
import time
from typing import Dict, List

class DeploymentManager:
    def __init__(self, config: Dict):
        self.config = config
        self.environment = config.get('environment', 'production')
    
    def run_command(self, command: str) -> Dict:
        """Run shell command"""
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                check=True
            )
            return {
                'success': True,
                'output': result.stdout,
                'error': None
            }
        except subprocess.CalledProcessError as e:
            return {
                'success': False,
                'output': None,
                'error': e.stderr
            }
    
    def pull_latest_code(self) -> bool:
        """Pull latest code from repository"""
        result = self.run_command('git pull origin main')
        return result['success']
    
    def build_docker_image(self, tag: str) -> bool:
        """Build Docker image"""
        result = self.run_command(f'docker build -t {tag} .')
        return result['success']
    
    def stop_containers(self, container_names: List[str]) -> bool:
        """Stop running containers"""
        for name in container_names:
            self.run_command(f'docker stop {name}')
            self.run_command(f'docker rm {name}')
        return True
    
    def start_containers(self, compose_file: str = 'docker-compose.yml') -> bool:
        """Start containers with docker-compose"""
        result = self.run_command(f'docker-compose -f {compose_file} up -d')
        return result['success']
    
    def run_migrations(self) -> bool:
        """Run database migrations"""
        result = self.run_command('docker-compose exec app python manage.py migrate')
        return result['success']
    
    def health_check(self, url: str, max_retries: int = 10) -> bool:
        """Check if application is healthy"""
        for i in range(max_retries):
            try:
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    print(f"Health check passed (attempt {i+1})")
                    return True
            except Exception as e:
                print(f"Health check failed (attempt {i+1}): {e}")
            
            time.sleep(5)
        
        return False
    
    def rollback(self, previous_tag: str) -> bool:
        """Rollback to previous version"""
        print(f"Rolling back to {previous_tag}...")
        
        # Stop current containers
        self.stop_containers(['app'])
        
        # Start with previous image
        result = self.run_command(f'docker run -d --name app {previous_tag}')
        
        return result['success']
    
    def deploy(self, version: str) -> bool:
        """Full deployment process"""
        print(f"Starting deployment of version {version}...")
        
        steps = [
            ('Pulling latest code', self.pull_latest_code),
            ('Building Docker image', lambda: self.build_docker_image(f'app:{version}')),
            ('Stopping old containers', lambda: self.stop_containers(['app'])),
            ('Starting new containers', self.start_containers),
            ('Running migrations', self.run_migrations),
        ]
        
        for step_name, step_func in steps:
            print(f"  {step_name}...")
            if not step_func():
                print(f"  ✗ {step_name} failed")
                return False
            print(f"  ✓ {step_name} completed")
        
        # Health check
        print("  Running health check...")
        if not self.health_check(self.config.get('health_check_url')):
            print("  ✗ Health check failed")
            return False
        
        print("✓ Deployment completed successfully")
        return True

# Usage
config = {
    'environment': 'production',
    'health_check_url': 'http://localhost:8000/health'
}

deployer = DeploymentManager(config)
success = deployer.deploy('v1.2.3')

if not success:
    print("Deployment failed, initiating rollback...")
    deployer.rollback('app:v1.2.2')
```

## Infrastructure Monitoring

### System Monitoring Script

```python
#!/usr/bin/env python3
"""System monitoring utilities"""

import psutil
import time
import smtplib
from email.mime.text import MIMEText
from typing import Dict, List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SystemMonitor:
    def __init__(self, thresholds: Dict[str, float] = None):
        self.thresholds = thresholds or {
            'cpu_percent': 80.0,
            'memory_percent': 80.0,
            'disk_percent': 90.0
        }
        self.alerts = []
    
    def get_cpu_usage(self) -> Dict:
        """Get CPU usage statistics"""
        cpu_percent = psutil.cpu_percent(interval=1, percpu=True)
        
        return {
            'total': sum(cpu_percent) / len(cpu_percent),
            'per_cpu': cpu_percent,
            'cores': len(cpu_percent)
        }
    
    def get_memory_usage(self) -> Dict:
        """Get memory usage statistics"""
        memory = psutil.virtual_memory()
        swap = psutil.swap_memory()
        
        return {
            'total': memory.total,
            'available': memory.available,
            'used': memory.used,
            'percent': memory.percent,
            'swap_total': swap.total,
            'swap_used': swap.used,
            'swap_percent': swap.percent
        }
    
    def get_disk_usage(self, path: str = '/') -> Dict:
        """Get disk usage statistics"""
        disk = psutil.disk_usage(path)
        
        return {
            'total': disk.total,
            'used': disk.used,
            'free': disk.free,
            'percent': disk.percent
        }
    
    def get_network_stats(self) -> Dict:
        """Get network I/O statistics"""
        net_io = psutil.net_io_counters()
        
        return {
            'bytes_sent': net_io.bytes_sent,
            'bytes_recv': net_io.bytes_recv,
            'packets_sent': net_io.packets_sent,
            'packets_recv': net_io.packets_recv,
            'errin': net_io.errin,
            'errout': net_io.errout,
            'dropin': net_io.dropin,
            'dropout': net_io.dropout
        }
    
    def get_process_list(self, top_n: int = 10) -> List[Dict]:
        """Get top processes by CPU usage"""
        processes = []
        
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                processes.append(proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        
        # Sort by CPU usage
        processes.sort(key=lambda x: x['cpu_percent'] or 0, reverse=True)
        
        return processes[:top_n]
    
    def check_thresholds(self) -> List[Dict]:
        """Check if any metrics exceed thresholds"""
        alerts = []
        
        cpu = self.get_cpu_usage()
        if cpu['total'] > self.thresholds['cpu_percent']:
            alerts.append({
                'type': 'cpu',
                'value': cpu['total'],
                'threshold': self.thresholds['cpu_percent'],
                'message': f"CPU usage at {cpu['total']:.1f}% (threshold: {self.thresholds['cpu_percent']}%)"
            })
        
        memory = self.get_memory_usage()
        if memory['percent'] > self.thresholds['memory_percent']:
            alerts.append({
                'type': 'memory',
                'value': memory['percent'],
                'threshold': self.thresholds['memory_percent'],
                'message': f"Memory usage at {memory['percent']:.1f}% (threshold: {self.thresholds['memory_percent']}%)"
            })
        
        disk = self.get_disk_usage()
        if disk['percent'] > self.thresholds['disk_percent']:
            alerts.append({
                'type': 'disk',
                'value': disk['percent'],
                'threshold': self.thresholds['disk_percent'],
                'message': f"Disk usage at {disk['percent']:.1f}% (threshold: {self.thresholds['disk_percent']}%)"
            })
        
        return alerts
    
    def send_alert(self, alert: Dict, email_config: Dict = None):
        """Send alert notification"""
        logger.warning(alert['message'])
        self.alerts.append(alert)
        
        if email_config:
            self.send_email_alert(alert, email_config)
    
    def send_email_alert(self, alert: Dict, config: Dict):
        """Send email alert"""
        msg = MIMEText(f"System Alert: {alert['message']}")
        msg['Subject'] = f"System Alert: {alert['type'].upper()}"
        msg['From'] = config['from_email']
        msg['To'] = config['to_email']
        
        try:
            with smtplib.SMTP(config['smtp_server'], config['smtp_port']) as server:
                server.starttls()
                server.login(config['username'], config['password'])
                server.send_message(msg)
            logger.info("Alert email sent successfully")
        except Exception as e:
            logger.error(f"Failed to send alert email: {e}")
    
    def monitor(self, interval: int = 60, email_config: Dict = None):
        """Continuous monitoring"""
        logger.info("Starting system monitoring...")
        
        while True:
            # Check thresholds
            alerts = self.check_thresholds()
            
            for alert in alerts:
                self.send_alert(alert, email_config)
            
            # Log system status
            cpu = self.get_cpu_usage()
            memory = self.get_memory_usage()
            disk = self.get_disk_usage()
            
            logger.info(
                f"CPU: {cpu['total']:.1f}% | "
                f"Memory: {memory['percent']:.1f}% | "
                f"Disk: {disk['percent']:.1f}%"
            )
            
            time.sleep(interval)

# Usage
monitor = SystemMonitor(thresholds={
    'cpu_percent': 80.0,
    'memory_percent': 80.0,
    'disk_percent': 90.0
})

# Get current stats
print("CPU:", monitor.get_cpu_usage())
print("Memory:", monitor.get_memory_usage())
print("Disk:", monitor.get_disk_usage())

# Start continuous monitoring
# email_config = {
#     'smtp_server': 'smtp.gmail.com',
#     'smtp_port': 587,
#     'username': 'your@email.com',
#     'password': 'your_password',
#     'from_email': 'your@email.com',
#     'to_email': 'admin@email.com'
# }
# monitor.monitor(interval=60, email_config=email_config)
```

### Log Analysis

```python
#!/usr/bin/env python3
"""Log analysis utilities"""

import re
from collections import Counter, defaultdict
from datetime import datetime
from typing import Dict, List, Tuple
import gzip

class LogAnalyzer:
    def __init__(self, log_file: str):
        self.log_file = log_file
        self.lines = []
        self.load_logs()
    
    def load_logs(self):
        """Load log file (supports gzip)"""
        if self.log_file.endswith('.gz'):
            with gzip.open(self.log_file, 'rt') as f:
                self.lines = f.readlines()
        else:
            with open(self.log_file, 'r') as f:
                self.lines = f.readlines()
    
    def count_by_level(self) -> Dict[str, int]:
        """Count log entries by level"""
        levels = Counter()
        
        for line in self.lines:
            if 'ERROR' in line:
                levels['ERROR'] += 1
            elif 'WARNING' in line:
                levels['WARNING'] += 1
            elif 'INFO' in line:
                levels['INFO'] += 1
            elif 'DEBUG' in line:
                levels['DEBUG'] += 1
        
        return dict(levels)
    
    def find_errors(self, context_lines: int = 3) -> List[Dict]:
        """Find all error entries with context"""
        errors = []
        
        for i, line in enumerate(self.lines):
            if 'ERROR' in line or 'CRITICAL' in line:
                # Get context
                start = max(0, i - context_lines)
                end = min(len(self.lines), i + context_lines + 1)
                context = self.lines[start:end]
                
                errors.append({
                    'line_number': i + 1,
                    'line': line.strip(),
                    'context': context
                })
        
        return errors
    
    def extract_timestamps(self) -> List[datetime]:
        """Extract timestamps from log entries"""
        timestamps = []
        pattern = r'\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}'
        
        for line in self.lines:
            match = re.search(pattern, line)
            if match:
                try:
                    ts = datetime.fromisoformat(match.group().replace('T', ' '))
                    timestamps.append(ts)
                except ValueError:
                    pass
        
        return timestamps
    
    def analyze_time_distribution(self) -> Dict[str, int]:
        """Analyze log distribution by hour"""
        hourly = Counter()
        timestamps = self.extract_timestamps()
        
        for ts in timestamps:
            hourly[ts.hour] += 1
        
        return dict(hourly)
    
    def find_patterns(self, pattern: str) -> List[Dict]:
        """Find lines matching a pattern"""
        matches = []
        regex = re.compile(pattern)
        
        for i, line in enumerate(self.lines):
            if regex.search(line):
                matches.append({
                    'line_number': i + 1,
                    'line': line.strip()
                })
        
        return matches
    
    def get_summary(self) -> Dict:
        """Get log summary"""
        return {
            'total_lines': len(self.lines),
            'levels': self.count_by_level(),
            'time_range': self.get_time_range(),
            'hourly_distribution': self.analyze_time_distribution()
        }
    
    def get_time_range(self) -> Tuple[datetime, datetime]:
        """Get time range of logs"""
        timestamps = self.extract_timestamps()
        
        if timestamps:
            return min(timestamps), max(timestamps)
        return None, None

# Usage
analyzer = LogAnalyzer('/var/log/app.log')

# Get summary
summary = analyzer.get_summary()
print(f"Total lines: {summary['total_lines']}")
print(f"Log levels: {summary['levels']}")

# Find errors
errors = analyzer.find_errors(context_lines=5)
print(f"\nFound {len(errors)} errors")

for error in errors[:5]:
    print(f"\nLine {error['line_number']}:")
    print(''.join(error['context']))
```

## Get the Complete DevOps Automation Toolkit

This guide covers the fundamentals, but my **DevOps Automation Toolkit** includes 10 production-ready scripts with:

- ✅ Advanced Docker management utilities
- ✅ CI/CD pipeline templates (GitHub Actions, GitLab CI)
- ✅ Deployment automation with rollback
- ✅ System monitoring with alerting
- ✅ Log analysis and pattern detection
- ✅ Infrastructure as Code examples

**Get instant access for just €23:**
[Download DevOps Automation Toolkit](https://pantaclementino.github.io/web-security-blog/products.html)

## Conclusion

DevOps automation is essential for modern software development. Start with containerization using Docker, implement CI/CD pipelines for automated testing and deployment, and set up monitoring to catch issues early. The key is to automate everything that can be automated.

What's your biggest DevOps challenge? Share in the comments!

---

*Tags: #Python #DevOps #Docker #CICD #Automation #Tutorial*
