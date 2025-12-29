# Data Model: Todo Console Application

## Task Entity

### Attributes
- **id** (int): Unique identifier assigned automatically, sequential starting from 1
- **title** (str): Brief description of the task, required field, non-empty
- **description** (str): Detailed explanation of the task, optional field
- **status** (bool): Completion status, default: False (incomplete)

### Relationships
- No relationships with other entities (standalone entity)

### Validation Rules
- `id`: Must be a positive integer, unique across all tasks
- `title`: Must be a non-empty string (length > 0)
- `description`: Optional, can be empty string
- `status`: Boolean value (True for complete, False for incomplete)

### State Transitions
- `status` can transition from False (incomplete) to True (complete) and back from True to False
- `id` is immutable once assigned
- `title` and `description` can be modified after creation

## Data Operations

### Create
- Generate next sequential ID based on current highest ID + 1
- Validate that title is not empty
- Set status to False (incomplete) by default
- Store in in-memory collection

### Read
- Retrieve task by ID (lookup by index in list: ID-1)
- List all tasks with their details

### Update
- Modify title, description, or status by ID
- Validate that title is not empty when updating

### Delete
- Remove task by ID
- Adjust IDs of subsequent tasks to maintain sequence (optional, or leave gaps)