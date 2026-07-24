import uuid
from fastapi import APIRouter, HTTPException, status
from app.schemas import IssueCreate, IssueOut, IssueStatus, IssueUpdate
from app.storage import load_data, save_data

# تحديد البادئة والوسوم
router = APIRouter(prefix="/api/v1/issues", tags=["Issues"])


# 1. جلب كافة المشكلات
@router.get("", response_model=list[IssueOut])
def get_issues():
    """retrieve all issues"""
    issues = load_data()
    return issues


# 2. إنشاء مشكلة جديدة
@router.post("", response_model=IssueOut, status_code=status.HTTP_201_CREATED)
def create_issue(issue: IssueCreate):
    """create a new issue"""
    issues = load_data()
    new_issue = {
        "id": str(uuid.uuid4()),
        "title": issue.title,
        "description": issue.description,
        "status": IssueStatus.open,
        "priority": issue.priority,
    }
    issues.append(new_issue)
    save_data(issues)
    return new_issue


# 3. جلب مشكلة محددة برقم الـ ID
@router.get("/{issue_id}", response_model=IssueOut)
def get_issue(issue_id: str):
    """retrieve a single issue by ID"""
    issues = load_data()
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found"
    )


# 4. تحديث بيانات مشكلة
@router.put("/{issue_id}", response_model=IssueOut)
def update_issue(issue_id: str, payload: IssueUpdate):
    """Update an existing issue."""
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue["id"] == issue_id:
            update_data = payload.model_dump(exclude_unset=True)
            issue.update(update_data)

            issues[index] = issue
            save_data(issues)
            return issue

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found"
    )


# 5. حذف مشكلة
@router.delete("/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_issue(issue_id: str):
    """delete a specific issue"""
    issues = load_data()
    for i, issue in enumerate(issues):
        if issue["id"] == issue_id:
            issues.pop(i)
            save_data(issues)
            return
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found"
    )