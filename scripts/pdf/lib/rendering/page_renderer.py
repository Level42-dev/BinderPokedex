"""
Page Renderer - Page layout and structure management

Handles page creation, card positioning, and page structure
for consistent layout across all PDF types.

Features:
- Page background and styling
- Card grid layout (3x3)
- Cutting guides
- Footer rendering
- Page navigation
"""

import logging
from typing import Tuple

from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm

try:
    from ..generation_options import validate_cut_layout
    from ..project_notice import FOOTER_TEXT
    from ..constants import (
        PAGE_WIDTH, PAGE_HEIGHT, PAGE_MARGIN, CARD_WIDTH, CARD_HEIGHT,
        CARDS_PER_ROW, CARDS_PER_COLUMN, GAP_X, GAP_Y
    )
except ImportError:
    from generation_options import validate_cut_layout
    from project_notice import FOOTER_TEXT
    # Fallback for direct imports
    from constants import (
        PAGE_WIDTH, PAGE_HEIGHT, PAGE_MARGIN, CARD_WIDTH, CARD_HEIGHT,
        CARDS_PER_ROW, CARDS_PER_COLUMN, GAP_X, GAP_Y
    )

logger = logging.getLogger(__name__)


class PageStyle:
    """Unified page styling constants."""
    
    # Dimensions
    PAGE_WIDTH = PAGE_WIDTH
    PAGE_HEIGHT = PAGE_HEIGHT
    PAGE_MARGIN = PAGE_MARGIN
    
    # Card grid
    CARD_WIDTH = CARD_WIDTH
    CARD_HEIGHT = CARD_HEIGHT
    CARDS_PER_ROW = CARDS_PER_ROW
    CARDS_PER_COLUMN = CARDS_PER_COLUMN
    GAP_X = GAP_X
    GAP_Y = GAP_Y
    CARDS_PER_PAGE = CARDS_PER_ROW * CARDS_PER_COLUMN
    PAPER_EDGE_BORDER = 5 * mm
    
    # Colors
    BACKGROUND_COLOR = '#FFFFFF'
    BORDER_COLOR = '#CCCCCC'
    GUIDE_COLOR = "#9C9C9C"
    FOOTER_COLOR = '#AAAAAA'
    
    # Cutting guides
    GUIDE_LINE_WIDTH = 0.5
    GUIDE_DASH_PATTERN = (2, 2)
    PAPER_EDGE_GUIDE_COLOR = "#B8B8B8"
    PAPER_EDGE_GUIDE_LINE_WIDTH = 0.2
    
    # Footer
    FOOTER_FONT_SIZE = 6


class PageRenderer:
    """Unified page layout renderer."""
    
    def __init__(self, cut_layout: str = "standard"):
        validate_cut_layout(cut_layout)
        self.style = PageStyle()
        self.use_paper_edges = cut_layout == "paper-edge"
        self.card_scale = 1.0
        if self.use_paper_edges:
            gutter = 2 * self.style.PAPER_EDGE_BORDER
            card_width = self.style.PAGE_WIDTH / self.style.CARDS_PER_ROW - gutter
            self.card_scale = card_width / self.style.CARD_WIDTH
            self.style.CARD_WIDTH = card_width
            self.style.CARD_HEIGHT *= self.card_scale
            self.style.GAP_X = self.style.GAP_Y = gutter
            self.grid_left = 0
            self.grid_top = self.style.PAGE_HEIGHT
        else:
            self.grid_left = self.style.PAGE_MARGIN - self.style.GAP_X / 2
            self.grid_top = self.style.PAGE_HEIGHT - self.style.PAGE_MARGIN + self.style.GAP_Y / 2

        self.cell_width = self.style.CARD_WIDTH + self.style.GAP_X
        self.cell_height = self.style.CARD_HEIGHT + self.style.GAP_Y
    
    def create_page(self, canvas_obj) -> None:
        """
        Create a new blank page with background. Cutting guides are now drawn last for visibility.
        
        Args:
            canvas_obj: ReportLab canvas object
        """
        # White background
        canvas_obj.setFillColor(HexColor(self.style.BACKGROUND_COLOR))
        canvas_obj.rect(0, 0, self.style.PAGE_WIDTH, self.style.PAGE_HEIGHT, 
                       fill=True, stroke=False)
        # Cutting guides will be drawn after cards and footer
    
    def add_card_to_page(self, canvas_obj, card_renderer, pokemon_data: dict, 
                        card_index: int, **render_kwargs) -> None:
        """
        Add a card to a page at the appropriate position.
        
        Args:
            canvas_obj: ReportLab canvas object
            card_renderer: CardRenderer instance
            pokemon_data: Pokémon data dictionary
            card_index: Card index on current page (0-8)
            **render_kwargs: Additional arguments for card_renderer.render_card()
        """
        x, y = self.calculate_card_position(card_index)
        if self.card_scale == 1.0:
            card_renderer.render_card(canvas_obj, pokemon_data, x, y, **render_kwargs)
            return

        # Scale the complete card, including its typography and any SVG template.
        canvas_obj.saveState()
        try:
            scale = self.card_scale
            canvas_obj.transform(scale, 0, 0, scale, x, y)
            card_renderer.render_card(canvas_obj, pokemon_data, 0, 0, **render_kwargs)
        finally:
            canvas_obj.restoreState()
    
    def calculate_card_position(self, card_index: int) -> Tuple[float, float]:
        """
        Calculate x, y position for a card on a page.
        
        Args:
            card_index: Index of card on current page (0-8 for 3x3 layout)
        
        Returns:
            (x, y) coordinates in points
        
        Raises:
            ValueError: If card_index is out of range (0-8)
        """
        if not (0 <= card_index < self.style.CARDS_PER_PAGE):
            raise ValueError(f"Card index must be 0-{self.style.CARDS_PER_PAGE - 1}, got {card_index}")
        
        row = card_index // self.style.CARDS_PER_ROW
        col = card_index % self.style.CARDS_PER_ROW
        
        x = self.grid_left + col * self.cell_width + self.style.GAP_X / 2
        y = self.grid_top - row * self.cell_height - self.style.GAP_Y / 2 - self.style.CARD_HEIGHT
        
        return (x, y)
    
    def draw_cutting_guides(self, canvas_obj) -> None:
        """
        Draw cutting guides for the selected layout.
        
        Lines run between cards and along the boundaries that need trimming.
        
        Args:
            canvas_obj: ReportLab canvas object
        """
        if self.use_paper_edges:
            canvas_obj.setLineWidth(self.style.PAPER_EDGE_GUIDE_LINE_WIDTH)
            canvas_obj.setStrokeColor(HexColor(self.style.PAPER_EDGE_GUIDE_COLOR))
            canvas_obj.setDash()
        else:
            canvas_obj.setLineWidth(self.style.GUIDE_LINE_WIDTH)
            canvas_obj.setStrokeColor(HexColor(self.style.GUIDE_COLOR))
            canvas_obj.setDash(*self.style.GUIDE_DASH_PATTERN)

        left, top = self.grid_left, self.grid_top
        columns, rows = self.style.CARDS_PER_ROW, self.style.CARDS_PER_COLUMN
        right = left + columns * self.cell_width
        vertical_end = 0 if self.use_paper_edges else top - rows * self.cell_height
        vertical_guides = range(1, columns) if self.use_paper_edges else range(columns + 1)
        horizontal_guides = range(1, rows + 1) if self.use_paper_edges else range(rows + 1)

        for col in vertical_guides:
            x = left + col * self.cell_width
            canvas_obj.line(x, top, x, vertical_end)

        for row in horizontal_guides:
            y = top - row * self.cell_height
            canvas_obj.line(left, y, right, y)

        canvas_obj.setDash()  # Reset to solid line

    def draw_card_trim_marks(self, canvas_obj, card_indices: list[int]) -> None:
        """Mark the exact edges of each printed card from outside its artwork."""
        gap = min(self.style.GAP_X, self.style.GAP_Y)
        inset, extent = gap / 20, gap / 3
        canvas_obj.saveState()
        canvas_obj.setLineWidth(self.style.GUIDE_LINE_WIDTH)
        canvas_obj.setStrokeColor(HexColor(self.style.GUIDE_COLOR))
        canvas_obj.setDash()
        marks = canvas_obj.beginPath()
        for index in card_indices:
            left, bottom = self.calculate_card_position(index)
            right = left + self.style.CARD_WIDTH
            top = bottom + self.style.CARD_HEIGHT
            for x, dx in ((left, -1), (right, 1)):
                for y, dy in ((bottom, -1), (top, 1)):
                    marks.moveTo(x + dx * inset, y)
                    marks.lineTo(x + dx * extent, y)
                    marks.moveTo(x, y + dy * inset)
                    marks.lineTo(x, y + dy * extent)
        canvas_obj.drawPath(marks)
        canvas_obj.restoreState()
    
    def add_footer(self, canvas_obj, footer_text: str = None) -> None:
        """
        Add footer text to a page.
        
        Default footer identifies the project and the final notice page.
        
        Args:
            canvas_obj: ReportLab canvas object
            footer_text: Optional custom footer text
        """
        if footer_text is None:
            footer_text = FOOTER_TEXT
        
        canvas_obj.setFont("Helvetica", self.style.FOOTER_FONT_SIZE)
        canvas_obj.setFillColor(HexColor(self.style.FOOTER_COLOR))
        canvas_obj.drawCentredString(self.style.PAGE_WIDTH / 2, 8, footer_text)
    
    def should_start_new_page(self, card_count: int) -> bool:
        """
        Determine if a new page should be started.
        
        Args:
            card_count: Total cards rendered so far
        
        Returns:
            True if new page should be started
        """
        return card_count > 0 and card_count % self.style.CARDS_PER_PAGE == 0
    
    def get_card_index_on_page(self, card_count: int) -> int:
        """
        Get the card index on the current page (0-8).
        
        Args:
            card_count: Total cards rendered so far
        
        Returns:
            Card index on current page (0-8)
        """
        return card_count % self.style.CARDS_PER_PAGE
    
    def get_page_number(self, card_count: int, include_cover: bool = True) -> int:
        """
        Calculate page number based on card count.
        
        Args:
            card_count: Total cards rendered so far
            include_cover: If True, adds 1 for cover page
        
        Returns:
            Current page number (1-indexed)
        """
        page_num = (card_count + self.style.CARDS_PER_PAGE - 1) // self.style.CARDS_PER_PAGE
        if include_cover:
            page_num += 1
        return page_num
    
    def get_total_pages(self, total_cards: int, include_cover: bool = True) -> int:
        """
        Calculate total pages needed.
        
        Args:
            total_cards: Total number of cards to render
            include_cover: If True, adds 1 for cover page
        
        Returns:
            Total page count
        """
        card_pages = (total_cards + self.style.CARDS_PER_PAGE - 1) // self.style.CARDS_PER_PAGE
        if include_cover:
            card_pages += 1
        return card_pages
