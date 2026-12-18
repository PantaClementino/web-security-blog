# API Testing Best Practices with Python

APIs are the backbone of modern applications. Testing them thoroughly ensures reliability, performance, and security. This guide covers everything from basic endpoint testing to advanced load testing and monitoring.

## Setting Up Your Testing Environment

```python
import requests
import pytest
import json
from typing import Dict, List, Any
import time

# Install required packages
# pip install requests pytest pytest-html allure-pytest
```

## Basic API Testing

### Testing GET Requests

```python
import requests

def test_get_users():
    """Test GET /users endpoint"""
    response = requests.get('https://api.example.com/users')
    
    # Status code
    assert response.status_code == 200
    
    # Response time
    assert response.elapsed.total_seconds() < 2
    
    # Content type
    assert response.headers['Content-Type'] == 'application/json'
    
    # Response body
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    
    # Validate structure
    user = data[0]
    assert 'id' in user
    assert 'name' in user
    assert 'email' in user

def test_get_user_by_id():
    """Test GET /users/{id} endpoint"""
    user_id = 1
    response = requests.get(f'https://api.example.com/users/{user_id}')
    
    assert response.status_code == 200
    
    user = response.json()
    assert user['id'] == user_id
    assert 'name' in user
```

### Testing POST Requests

```python
def test_create_user():
    """Test POST /users endpoint"""
    payload = {
        'name': 'John Doe',
        'email': 'john@example.com',
        'role': 'user'
    }
    
    response = requests.post(
        'https://api.example.com/users',
        json=payload,
        headers={'Content-Type': 'application/json'}
    )
    
    assert response.status_code == 201
    
    created_user = response.json()
    assert created_user['name'] == payload['name']
    assert created_user['email'] == payload['email']
    assert 'id' in created_user
```

### Testing PUT/PATCH Requests

```python
def test_update_user():
    """Test PUT /users/{id} endpoint"""
    user_id = 1
    payload = {
        'name': 'Jane Doe',
        'email': 'jane@example.com'
    }
    
    response = requests.put(
        f'https://api.example.com/users/{user_id}',
        json=payload
    )
    
    assert response.status_code == 200
    
    updated_user = response.json()
    assert updated_user['name'] == payload['name']
    assert updated_user['email'] == payload['email']

def test_partial_update_user():
    """Test PATCH /users/{id} endpoint"""
    user_id = 1
    payload = {'name': 'Jane Smith'}
    
    response = requests.patch(
        f'https://api.example.com/users/{user_id}',
        json=payload
    )
    
    assert response.status_code == 200
    
    updated_user = response.json()
    assert updated_user['name'] == payload['name']
```

### Testing DELETE Requests

```python
def test_delete_user():
    """Test DELETE /users/{id} endpoint"""
    user_id = 1
    
    response = requests.delete(f'https://api.example.com/users/{user_id}')
    
    assert response.status_code in [200, 204]
    
    # Verify deletion
    get_response = requests.get(f'https://api.example.com/users/{user_id}')
    assert get_response.status_code == 404
```

## Authentication Testing

### Token-Based Authentication

```python
class APIClient:
    def __init__(self, base_url, username, password):
        self.base_url = base_url
        self.session = requests.Session()
        self.token = None
        self.username = username
        self.password = password
    
    def login(self):
        """Authenticate and get token"""
        response = self.session.post(
            f'{self.base_url}/auth/login',
            json={
                'username': self.username,
                'password': self.password
            }
        )
        
        assert response.status_code == 200
        
        data = response.json()
        self.token = data['token']
        self.session.headers.update({
            'Authorization': f'Bearer {self.token}'
        })
        
        return self.token
    
    def logout(self):
        """Logout and clear token"""
        if self.token:
            self.session.post(f'{self.base_url}/auth/logout')
            self.session.headers.pop('Authorization', None)
            self.token = None

def test_authenticated_endpoint():
    """Test endpoint requiring authentication"""
    client = APIClient('https://api.example.com', 'user', 'pass')
    client.login()
    
    try:
        response = client.session.get(f'{client.base_url}/protected/resource')
        assert response.status_code == 200
    finally:
        client.logout()
```

### OAuth2 Testing

```python
def test_oauth2_flow():
    """Test OAuth2 authorization code flow"""
    # Step 1: Get authorization code
    auth_response = requests.get(
        'https://api.example.com/oauth/authorize',
        params={
            'client_id': 'your_client_id',
            'redirect_uri': 'https://yourapp.com/callback',
            'response_type': 'code',
            'scope': 'read write'
        }
    )
    
    # Extract authorization code from redirect
    auth_code = extract_code_from_redirect(auth_response)
    
    # Step 2: Exchange code for token
    token_response = requests.post(
        'https://api.example.com/oauth/token',
        data={
            'grant_type': 'authorization_code',
            'code': auth_code,
            'client_id': 'your_client_id',
            'client_secret': 'your_client_secret',
            'redirect_uri': 'https://yourapp.com/callback'
        }
    )
    
    assert token_response.status_code == 200
    
    token_data = token_response.json()
    access_token = token_data['access_token']
    
    # Step 3: Use access token
    api_response = requests.get(
        'https://api.example.com/protected/resource',
        headers={'Authorization': f'Bearer {access_token}'}
    )
    
    assert api_response.status_code == 200
```

## Schema Validation

### Using JSON Schema

```python
from jsonschema import validate, ValidationError

USER_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string", "minLength": 1},
        "email": {"type": "string", "format": "email"},
        "role": {"type": "string", "enum": ["admin", "user", "guest"]},
        "created_at": {"type": "string", "format": "date-time"}
    },
    "required": ["id", "name", "email"]
}

def test_user_schema():
    """Validate user response against schema"""
    response = requests.get('https://api.example.com/users/1')
    user_data = response.json()
    
    try:
        validate(instance=user_data, schema=USER_SCHEMA)
        print("Schema validation passed")
    except ValidationError as e:
        pytest.fail(f"Schema validation failed: {e.message}")
```

### Custom Validation

```python
def validate_user_response(user: Dict[str, Any]) -> bool:
    """Custom validation for user response"""
    required_fields = ['id', 'name', 'email']
    
    # Check required fields
    for field in required_fields:
        if field not in user:
            raise AssertionError(f"Missing required field: {field}")
    
    # Validate field types
    if not isinstance(user['id'], int):
        raise AssertionError("id must be an integer")
    
    if not isinstance(user['name'], str) or len(user['name']) == 0:
        raise AssertionError("name must be a non-empty string")
    
    # Validate email format
    if '@' not in user['email']:
        raise AssertionError("email must be valid")
    
    return True

def test_user_validation():
    """Test user response validation"""
    response = requests.get('https://api.example.com/users/1')
    user_data = response.json()
    
    assert validate_user_response(user_data)
```

## Performance Testing

### Load Testing

```python
import concurrent.futures
import statistics

def load_test_endpoint(url, num_requests=100, max_workers=10):
    """Perform load test on endpoint"""
    response_times = []
    errors = 0
    
    def make_request():
        start_time = time.time()
        try:
            response = requests.get(url, timeout=10)
            elapsed = time.time() - start_time
            return elapsed, response.status_code
        except Exception as e:
            return time.time() - start_time, None
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(make_request) for _ in range(num_requests)]
        
        for future in concurrent.futures.as_completed(futures):
            elapsed, status_code = future.result()
            
            if status_code == 200:
                response_times.append(elapsed)
            else:
                errors += 1
    
    if response_times:
        return {
            'total_requests': num_requests,
            'successful_requests': len(response_times),
            'failed_requests': errors,
            'success_rate': len(response_times) / num_requests * 100,
            'avg_response_time': statistics.mean(response_times),
            'min_response_time': min(response_times),
            'max_response_time': max(response_times),
            'p50': statistics.median(response_times),
            'p95': sorted(response_times)[int(len(response_times) * 0.95)],
            'p99': sorted(response_times)[int(len(response_times) * 0.99)],
            'requests_per_second': num_requests / sum(response_times)
        }
    
    return None

def test_api_performance():
    """Test API performance under load"""
    results = load_test_endpoint(
        'https://api.example.com/users',
        num_requests=100,
        max_workers=10
    )
    
    print(f"Load Test Results:")
    print(f"  Success Rate: {results['success_rate']:.2f}%")
    print(f"  Avg Response Time: {results['avg_response_time']:.3f}s")
    print(f"  P95 Response Time: {results['p95']:.3f}s")
    print(f"  Requests/Second: {results['requests_per_second']:.2f}")
    
    # Assertions
    assert results['success_rate'] >= 99.0
    assert results['p95'] < 2.0
    assert results['requests_per_second'] > 10
```

### Stress Testing

```python
def stress_test(url, duration_seconds=60):
    """Stress test API for specified duration"""
    start_time = time.time()
    request_count = 0
    error_count = 0
    response_times = []
    
    while time.time() - start_time < duration_seconds:
        try:
            req_start = time.time()
            response = requests.get(url, timeout=10)
            elapsed = time.time() - req_start
            
            response_times.append(elapsed)
            request_count += 1
            
            if response.status_code != 200:
                error_count += 1
        except Exception:
            error_count += 1
            request_count += 1
    
    return {
        'duration': duration_seconds,
        'total_requests': request_count,
        'errors': error_count,
        'error_rate': error_count / request_count * 100,
        'avg_response_time': statistics.mean(response_times) if response_times else 0,
        'max_response_time': max(response_times) if response_times else 0,
        'requests_per_second': request_count / duration_seconds
    }
```

## Error Handling Testing

### Testing Error Responses

```python
def test_404_not_found():
    """Test 404 response for non-existent resource"""
    response = requests.get('https://api.example.com/users/99999')
    
    assert response.status_code == 404
    
    error_data = response.json()
    assert 'error' in error_data
    assert error_data['error'] == 'User not found'

def test_400_bad_request():
    """Test 400 response for invalid data"""
    invalid_payload = {
        'name': '',  # Empty name
        'email': 'invalid-email'  # Invalid email
    }
    
    response = requests.post(
        'https://api.example.com/users',
        json=invalid_payload
    )
    
    assert response.status_code == 400
    
    error_data = response.json()
    assert 'errors' in error_data
    assert 'name' in error_data['errors']
    assert 'email' in error_data['errors']

def test_401_unauthorized():
    """Test 401 response for missing authentication"""
    response = requests.get('https://api.example.com/protected/resource')
    
    assert response.status_code == 401
    
    error_data = response.json()
    assert 'error' in error_data
    assert error_data['error'] == 'Authentication required'

def test_403_forbidden():
    """Test 403 response for insufficient permissions"""
    # Login as regular user
    client = APIClient('https://api.example.com', 'user', 'pass')
    client.login()
    
    try:
        # Try to access admin endpoint
        response = client.session.get('https://api.example.com/admin/users')
        
        assert response.status_code == 403
        
        error_data = response.json()
        assert 'error' in error_data
        assert error_data['error'] == 'Insufficient permissions'
    finally:
        client.logout()

def test_429_rate_limit():
    """Test 429 response for rate limiting"""
    # Make many requests quickly
    for _ in range(100):
        response = requests.get('https://api.example.com/users')
        
        if response.status_code == 429:
            # Rate limit hit
            assert 'Retry-After' in response.headers
            
            retry_after = int(response.headers['Retry-After'])
            assert retry_after > 0
            
            error_data = response.json()
            assert 'error' in error_data
            assert 'rate limit' in error_data['error'].lower()
            break
```

## API Monitoring

### Health Check

```python
def test_api_health():
    """Test API health endpoint"""
    response = requests.get('https://api.example.com/health')
    
    assert response.status_code == 200
    
    health_data = response.json()
    assert health_data['status'] == 'healthy'
    assert 'version' in health_data
    assert 'uptime' in health_data
    assert 'database' in health_data
    assert health_data['database'] == 'connected'
```

### Monitoring Script

```python
class APIMonitor:
    def __init__(self, endpoints: List[Dict[str, str]]):
        self.endpoints = endpoints
        self.results = []
    
    def check_endpoint(self, endpoint: Dict[str, str]) -> Dict[str, Any]:
        """Check single endpoint"""
        start_time = time.time()
        
        try:
            response = requests.get(
                endpoint['url'],
                timeout=endpoint.get('timeout', 10)
            )
            
            elapsed = time.time() - start_time
            
            return {
                'name': endpoint['name'],
                'url': endpoint['url'],
                'status_code': response.status_code,
                'response_time': elapsed,
                'healthy': response.status_code == 200 and elapsed < 2.0,
                'timestamp': time.time()
            }
        
        except Exception as e:
            return {
                'name': endpoint['name'],
                'url': endpoint['url'],
                'status_code': None,
                'response_time': time.time() - start_time,
                'healthy': False,
                'error': str(e),
                'timestamp': time.time()
            }
    
    def monitor(self, interval_seconds=60):
        """Monitor endpoints continuously"""
        while True:
            print(f"\n[{time.strftime('%Y-%m-%d %H:%M:%S')}] Checking endpoints...")
            
            for endpoint in self.endpoints:
                result = self.check_endpoint(endpoint)
                self.results.append(result)
                
                status = "✓" if result['healthy'] else "✗"
                print(f"  {status} {result['name']}: {result['response_time']:.3f}s")
                
                if not result['healthy']:
                    self.send_alert(result)
            
            time.sleep(interval_seconds)
    
    def send_alert(self, result: Dict[str, Any]):
        """Send alert for unhealthy endpoint"""
        # Implement your alerting logic here
        # Email, Slack, PagerDuty, etc.
        print(f"  ALERT: {result['name']} is down!")
    
    def get_uptime(self, hours=24) -> Dict[str, float]:
        """Calculate uptime percentage"""
        cutoff = time.time() - (hours * 3600)
        recent_results = [r for r in self.results if r['timestamp'] > cutoff]
        
        if not recent_results:
            return {}
        
        total_checks = len(recent_results)
        healthy_checks = sum(1 for r in recent_results if r['healthy'])
        
        return {
            'uptime_percentage': healthy_checks / total_checks * 100,
            'total_checks': total_checks,
            'healthy_checks': healthy_checks
        }

# Usage
endpoints = [
    {'name': 'API', 'url': 'https://api.example.com/health', 'timeout': 5},
    {'name': 'Users', 'url': 'https://api.example.com/users', 'timeout': 10},
    {'name': 'Products', 'url': 'https://api.example.com/products', 'timeout': 10}
]

monitor = APIMonitor(endpoints)
# monitor.monitor(interval_seconds=60)
```

## Test Organization with Pytest

### Test Structure

```
tests/
├── conftest.py          # Shared fixtures
├── test_users.py        # User endpoint tests
├── test_products.py     # Product endpoint tests
├── test_auth.py         # Authentication tests
├── test_performance.py  # Performance tests
└── utils/
    ├── api_client.py    # API client wrapper
    └── validators.py    # Response validators
```

### Fixtures

```python
# conftest.py
import pytest
import requests

@pytest.fixture
def api_client():
    """API client fixture"""
    class APIClient:
        def __init__(self):
            self.base_url = 'https://api.example.com'
            self.session = requests.Session()
        
        def get(self, endpoint, **kwargs):
            return self.session.get(f'{self.base_url}{endpoint}', **kwargs)
        
        def post(self, endpoint, **kwargs):
            return self.session.post(f'{self.base_url}{endpoint}', **kwargs)
        
        def put(self, endpoint, **kwargs):
            return self.session.put(f'{self.base_url}{endpoint}', **kwargs)
        
        def delete(self, endpoint, **kwargs):
            return self.session.delete(f'{self.base_url}{endpoint}', **kwargs)
    
    return APIClient()

@pytest.fixture
def authenticated_client(api_client):
    """Authenticated API client fixture"""
    # Login
    response = api_client.post('/auth/login', json={
        'username': 'testuser',
        'password': 'testpass'
    })
    
    token = response.json()['token']
    api_client.session.headers.update({
        'Authorization': f'Bearer {token}'
    })
    
    yield api_client
    
    # Logout
    api_client.post('/auth/logout')

@pytest.fixture
def sample_user():
    """Sample user data fixture"""
    return {
        'name': 'Test User',
        'email': 'test@example.com',
        'role': 'user'
    }
```

### Running Tests

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_users.py

# Run with verbose output
pytest -v tests/

# Run with HTML report
pytest --html=report.html tests/

# Run performance tests only
pytest -m performance tests/

# Run with coverage
pytest --cov=api tests/
```

## Get the Complete API Testing Toolkit

This guide covers the essentials, but my **API Testing Toolkit** includes 10 production-ready scripts with:

- ✅ Advanced load testing with detailed metrics
- ✅ Schema validation with JSON Schema
- ✅ OAuth2 testing utilities
- ✅ API monitoring with alerting
- ✅ Performance benchmarking tools
- ✅ Automated test report generation

**Get instant access for just €17:**
[Download API Testing Toolkit](https://pantaclementino.github.io/web-security-blog/products.html)

## Conclusion

API testing is crucial for ensuring reliability and performance. Start with basic endpoint testing, add authentication and validation, then move to performance and monitoring. Use pytest for organization and automation.

What's your biggest API testing challenge? Share in the comments!

---

*Tags: #Python #APITesting #Automation #Testing #Tutorial*
