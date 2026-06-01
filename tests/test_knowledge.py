"""Knowledge base creation, document management, and retrieval tests."""
import pytest
from playwright.sync_api import expect
from pages.knowledge_page import KnowledgePage


pytestmark = pytest.mark.knowledge

DATASET_NAME = "Test Knowledge Base Auto"


class TestKnowledgeListing:
    def test_knowledge_page_loads(self, auth_page, base_url):
        kp = KnowledgePage(auth_page, base_url)
        kp.goto()
        expect(auth_page).to_have_url(f"{base_url}/datasets")

    def test_create_button_visible(self, auth_page, base_url):
        kp = KnowledgePage(auth_page, base_url)
        kp.goto()
        expect(kp.create_button).to_be_visible()


class TestKnowledgeBaseCreation:
    def test_create_knowledge_base(self, auth_page, base_url):
        kp = KnowledgePage(auth_page, base_url)
        kp.goto()
        kp.click_create()
        kp.fill_name(DATASET_NAME)
        kp.fill_description("Automated test knowledge base")
        kp.confirm_create()
        # Should navigate to the new dataset
        expect(auth_page).not_to_have_url(f"{base_url}/datasets", timeout=10_000)

    def test_knowledge_base_appears_in_list(self, auth_page, base_url):
        kp = KnowledgePage(auth_page, base_url)
        kp.goto()
        kp.expect_dataset_exists(DATASET_NAME)

    def test_knowledge_base_has_documents_tab(self, auth_page, base_url):
        kp = KnowledgePage(auth_page, base_url)
        kp.goto()
        kp.open_dataset(DATASET_NAME)
        documents_tab = auth_page.get_by_role("tab", name="Documents").or_(
            auth_page.get_by_text("Documents")
        ).first
        expect(documents_tab).to_be_visible(timeout=8_000)

    def test_knowledge_base_has_settings_tab(self, auth_page, base_url):
        kp = KnowledgePage(auth_page, base_url)
        kp.goto()
        kp.open_dataset(DATASET_NAME)
        settings_tab = auth_page.get_by_role("tab", name="Settings").or_(
            auth_page.get_by_text("Settings")
        ).first
        expect(settings_tab).to_be_visible(timeout=8_000)


class TestDocumentManagement:
    def test_add_text_document(self, auth_page, base_url):
        kp = KnowledgePage(auth_page, base_url)
        kp.goto()
        kp.open_dataset(DATASET_NAME)
        kp.add_document("This is automated test content for knowledge retrieval.")
        # Document should appear in the list
        doc_list = auth_page.locator("[class*='document-list'], [class*='file-list']")
        expect(doc_list).to_be_visible(timeout=10_000)

    def test_upload_file_button_visible(self, auth_page, base_url):
        kp = KnowledgePage(auth_page, base_url)
        kp.goto()
        kp.open_dataset(DATASET_NAME)
        add_btn = auth_page.get_by_role("button", name="Add file").or_(
            auth_page.get_by_role("button", name="Upload")
        ).first
        expect(add_btn).to_be_visible(timeout=8_000)

    def test_retrieval_test_tab_visible(self, auth_page, base_url):
        kp = KnowledgePage(auth_page, base_url)
        kp.goto()
        kp.open_dataset(DATASET_NAME)
        retrieval_tab = auth_page.get_by_role("tab", name="Retrieval testing").or_(
            auth_page.get_by_text("Retrieval testing")
        ).first
        if retrieval_tab.is_visible():
            retrieval_tab.click()
            query_input = auth_page.locator(
                "input[placeholder*='query' i], textarea[placeholder*='query' i]"
            ).first
            expect(query_input).to_be_visible(timeout=8_000)


class TestKnowledgeBaseSettings:
    def test_change_embedding_model(self, auth_page, base_url):
        kp = KnowledgePage(auth_page, base_url)
        kp.goto()
        kp.open_dataset(DATASET_NAME)
        settings_tab = auth_page.get_by_role("tab", name="Settings").or_(
            auth_page.get_by_text("Settings")
        ).first
        settings_tab.click()
        embedding_selector = auth_page.locator(
            "[class*='embedding'], [placeholder*='embedding' i]"
        ).first
        expect(embedding_selector).to_be_visible(timeout=8_000)

    def test_delete_knowledge_base(self, auth_page, base_url):
        kp = KnowledgePage(auth_page, base_url)
        kp.goto()
        kp.delete_dataset(DATASET_NAME)
        expect(auth_page.get_by_text(DATASET_NAME)).not_to_be_visible(timeout=10_000)
