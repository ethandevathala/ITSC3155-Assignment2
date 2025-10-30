from fastapi.testclient import TestClient
from ..controllers import orders, sandwiches, resources, recipes, order_details
from ..main import app
import pytest

# Create a test client for the app
client = TestClient(app)

# Fixture to mock the database session
@pytest.fixture
def db_session(mocker):
    return mocker.Mock()

# Test for creating an order
def test_create_order(db_session):
    order_data = {"customer_name": "John Doe", "description": "Test order"}
    order_object = schemas.OrderCreate(**order_data)

    created_order = orders.create(db_session, order_object)

    assert created_order is not None
    assert created_order.customer_name == "John Doe"
    assert created_order.description == "Test order"

# Test for creating a sandwich
def test_create_sandwich(db_session):
    sandwich_data = {"sandwich_name": "Club Sandwich", "price": 5.99}
    sandwich_object = schemas.SandwichCreate(**sandwich_data)

    created_sandwich = sandwiches.create(db_session, sandwich_object)

    assert created_sandwich is not None
    assert created_sandwich.sandwich_name == "Club Sandwich"
    assert created_sandwich.price == 5.99

# Test for creating a resource
def test_create_resource(db_session):
    resource_data = {"item": "Lettuce", "amount": 100}
    resource_object = schemas.ResourceCreate(**resource_data)

    created_resource = resources.create(db_session, resource_object)

    assert created_resource is not None
    assert created_resource.item == "Lettuce"
    assert created_resource.amount == 100

# Test for creating a recipe
def test_create_recipe(db_session):
    recipe_data = {"sandwich_id": 1, "resource_id": 1, "amount": 50}
    recipe_object = schemas.RecipeCreate(**recipe_data)

    created_recipe = recipes.create(db_session, recipe_object)

    assert created_recipe is not None
    assert created_recipe.sandwich_id == 1
    assert created_recipe.resource_id == 1
    assert created_recipe.amount == 50

# Test for creating an order detail
def test_create_order_detail(db_session):
    order_detail_data = {"order_id": 1, "sandwich_id": 1, "amount": 2}
    order_detail_object = schemas.OrderDetailCreate(**order_detail_data)

    created_order_detail = order_details.create(db_session, order_detail_object)

    assert created_order_detail is not None
    assert created_order_detail.order_id == 1
    assert created_order_detail.sandwich_id == 1
    assert created_order_detail.amount == 2

