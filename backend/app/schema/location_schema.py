from datetime import date
from typing import List, Optional, Dict
from pydantic import BaseModel, Field

class SAUStaffGet(BaseModel):
    id: int
    first_name: str
    last_name: str
    title: Optional[str]
    admin_type: str
    email: Optional[str]

    class Config:
        from_attributes = True
        populate_by_name = True

class SAUGet(BaseModel):
    id: int
    name: str
    address1: Optional[str]
    address2: Optional[str]
    town: Optional[str]
    state: Optional[str]
    zip: Optional[str]
    phone: Optional[str]
    fax: Optional[str]
    webpage: Optional[str]
    town_id_fk: Optional[int] = Field(alias='town_id')
    staff: List[SAUStaffGet] = []

    class Config:
        from_attributes = True
        populate_by_name = True

class GradeGet(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True

class DistrictGet(BaseModel):
    id: int
    name: str
    sau_id_fk: Optional[int] = Field(alias='sau_id')
    is_public: bool
    is_current: bool = True
    # 'district', 'charter' (a charter school's board) or 'private' (a private school's operator)
    kind: str = 'district'
    towns: Optional[List[int]] = None
    grades: List[GradeGet] = []

    class Config:
        from_attributes = True
        populate_by_name = True

class RegionGet(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True

class SchoolTypeGet(BaseModel):
    id: int
    name: str
    code: Optional[str] = None

    class Config:
        from_attributes = True

class TownGet(BaseModel):
    id: int
    name: str
    district_ids: Optional[List[int]] = None

    class Config:
        from_attributes = True
        populate_by_name = True

class SchoolGet(BaseModel):
    """
    Schema for returning school information.
    
    The latest_enrollment field is a dictionary where:
    - Keys are grade names (e.g., "K", "1", "2", etc.)
    - Values are the number of students enrolled in that grade
    - A special "total" key contains the total enrollment across all grades
    - If no enrollment data exists, this will be an empty dictionary
    """
    id: int
    name: str
    sau_id_fk: Optional[int] = Field(alias='sau_id')
    district_id_fk: Optional[int] = Field(alias='district_id')
    region_id_fk: Optional[int] = Field(alias='region_id')
    school_type_id_fk: Optional[int] = Field(alias='school_type_id')
    town_id_fk: Optional[int] = Field(alias='town_id')
    principal_first_name: Optional[str]
    principal_last_name: Optional[str]
    address1: Optional[str]
    address2: Optional[str]
    city: Optional[str]
    state: Optional[str]
    zip: Optional[str]
    phone: Optional[str]
    fax: Optional[str]
    email: Optional[str]
    county: Optional[str]
    webpage: Optional[str]
    is_current: bool = True
    # Its district's kind: 'district', 'charter' or 'private'
    kind: Optional[str] = None
    # When the state's record of it starts (when it opened, or was renumbered or reorganized)
    open_date: Optional[date] = None
    # The topics it opened too recently to have figures in yet: enrollment, test_scores, graduation, safety
    not_yet_reported: List[str] = []
    school_type: Optional[SchoolTypeGet] = None
    grades: List[GradeGet] = []
    enrollment: Optional[Dict[int, int]] = None
    latest_enrollment: Optional[Dict[str, int]] = None

    class Config:
        from_attributes = True
        populate_by_name = True 

class ReceivingSchoolGet(BaseModel):
    """A school a district's students attend for the grades it doesn't run: the grades of the arrangement that it teaches"""
    id: int
    name: str
    grade_low: int  # 0 is kindergarten
    grade_high: int


class DistrictServiceGet(BaseModel):
    """
    Where a district sends its students for grades it doesn't run itself, as an arrangement in effect or already
    signed: another New Hampshire district (with its schools that teach those grades) or a school outside the
    state. A renewal already signed is folded into the contract it follows, so `ends` is the later end; `upcoming`
    marks one that hasn't started yet.
    """
    grade_low: int  # 0 is kindergarten
    grade_high: int
    # tuition_contract, area_agreement, cooperative, choice, no_contract, interstate_district or joint_maintenance
    arrangement: str
    starts: Optional[date] = None
    ends: Optional[date] = None
    upcoming: bool = False
    source_url: str
    receiving_district_id: Optional[int] = None
    receiving_district_name: Optional[str] = None
    outside_school_name: Optional[str] = None
    outside_school_state: Optional[str] = None
    outside_school_url: Optional[str] = None
    schools: List[ReceivingSchoolGet] = []
