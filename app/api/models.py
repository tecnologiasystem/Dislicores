"""
Modelos Pydantic para la API Gateway
Modelos de request/response basados en el OpenAPI del tercero
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


# ==================== CALLS ====================
class CallScriptDto(BaseModel):
    id: Optional[str] = None
    name: str
    greeting: str
    objective: str
    policy: str


class StartCallRequest(BaseModel):
    preRecorded: bool
    to: str
    externalId: Optional[str] = None
    name: Optional[str] = None
    scriptId: Optional[str] = None
    script: Optional[CallScriptDto] = None
    taskId: Optional[str] = None
    taskCustomer: Optional[Dict[str, Any]] = None
    taskLead: Optional[List[str]] = None


class BulkStartCallRequestItem(BaseModel):
    preRecorded: bool
    to: str
    externalId: Optional[str] = None
    name: Optional[str] = None
    scriptId: Optional[str] = None
    script: Optional[CallScriptDto] = None
    taskId: Optional[str] = None
    taskCustomer: Optional[Dict[str, Any]] = None
    taskLead: Optional[List[str]] = None


class BulkStartCallRequest(BaseModel):
    items: List[BulkStartCallRequestItem]


# ==================== CAMPAIGNS ====================
class CampaignRequest(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    sequences: Optional[List[Dict[str, Any]]] = None
    redialingRules: Optional[str] = None
    contactLists: Optional[List[Dict[str, Any]]] = None


class AddContactRequest(BaseModel):
    contactId: Optional[str] = None


class AddRemoveContactsRequest(BaseModel):
    contactIds: List[str]


# ==================== CONTACTS ====================
class ContactPhoneNumber(BaseModel):
    number: str
    type: Optional[str] = Field(default="mobile")


class ContactRequest(BaseModel):
    status: Optional[str] = None
    firstName: Optional[str] = None
    lastName: Optional[str] = None
    emails: Optional[List[str]] = None
    phoneNumbers: Optional[List[ContactPhoneNumber]] = None
    businessName: Optional[str] = None
    source: Optional[str] = None
    additionalData: Optional[Dict[str, Any]] = None
    contactListIds: Optional[List[str]] = None


class BulkAddContactsRequest(BaseModel):
    items: List[ContactRequest]


# ==================== CONTACT LISTS ====================
class ContactListRequest(BaseModel):
    name: str
    description: Optional[str] = None


# ==================== SCRIPTS ====================
class PhoneScriptFaqRequest(BaseModel):
    id: Optional[str] = None
    question: Optional[str] = None
    answer: Optional[str] = None


class PhoneScriptRequest(BaseModel):
    name: Optional[str] = None
    direction: Optional[str] = None
    agentName: Optional[str] = None
    greeting: str
    goodbye: Optional[str] = None
    useCaseAssociations: Optional[List[Any]] = None
    voicemail: Optional[str] = None
    voice: Optional[str] = None
    voiceProvider: Optional[Any] = None
    giveSurvey: Optional[bool] = None
    faqs: Optional[List[PhoneScriptFaqRequest]] = None
    postCallScripts: Optional[List[Any]] = None
    knowledgeBase: Optional[Any] = None


class BlasterScriptRequest(BaseModel):
    name: Optional[str] = None
    direction: Optional[str] = None
    message: str


class EmailScriptRequest(BaseModel):
    name: Optional[str] = None
    direction: Optional[str] = None
    subject: Optional[str] = None
    body: Optional[str] = None


class TextScriptRequest(BaseModel):
    name: Optional[str] = None
    direction: Optional[str] = None
    message: Optional[str] = None


class UseCaseAssociationRequest(BaseModel):
    id: Optional[str] = None
    order: Optional[int] = None
    status: Optional[str] = None


# ==================== DATA EXTRACTION ====================
class DataExtractionFieldDto(BaseModel):
    id: Optional[str] = None
    isActive: Optional[bool] = None
    name: Optional[str] = None
    description: Optional[str] = None
    type: Optional[str] = None
    isRequired: Optional[bool] = None
    format: Optional[str] = None
    pattern: Optional[str] = None
    enum: Optional[List[str]] = None
    minimum: Optional[int] = None
    maximum: Optional[int] = None


# ==================== ORGANIZATION ====================
class UpdateOrgRequest(BaseModel):
    extractionDataPoints: Optional[Dict[str, List[Dict[str, str]]]] = None
    # Otros campos según necesidad


# ==================== REDIALING RULES ====================
class RedialingRulesCreateRequest(BaseModel):
    outreachMaxAttempts: Optional[int] = None
    outreachMaxAttemptsForNumber: Optional[int] = None
    name: Optional[str] = None
    outcomes: Optional[List[Dict[str, str]]] = None
    systemActions: Optional[Dict[str, List[Dict[str, Optional[str]]]]] = None


# ==================== SEQUENCES ====================
class SequenceScheduleCreateRequest(BaseModel):
    # Campos según API del tercero
    pass


class SequenceCreateUpdateRequest(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    schedule: Optional[SequenceScheduleCreateRequest] = None


# ==================== USE CASES ====================
class UseCaseAction(BaseModel):
    description: str
    type: Optional[str] = None


class UseCaseRequest(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    actions: Optional[List[UseCaseAction]] = None


# ==================== WEBHOOKS ====================
class WebhookRequest(BaseModel):
    url: str
    events: Optional[List[str]] = None


# ==================== SMS ====================
class SmsSendRequest(BaseModel):
    to: Optional[str] = None
    from_: Optional[str] = Field(None, alias="from")
    message: Optional[str] = None


# ==================== SESSIONS ====================
class CreateSessionRequest(BaseModel):
    userKey: str
    assistantId: Optional[str] = None
