const FloatingNavbar = document.getElementById("FloatingNavbar");
const NavigationMenuToggle = document.getElementById("NavigationMenuToggle");
const FloatingMenuPanel = document.getElementById("FloatingMenuPanel");
const FloatingSidebar = document.getElementById("FloatingSidebar");
const ScrollTopButton = document.getElementById("ScrollTopButton");
const InstallationTabs = document.getElementById("InstallationTabs");
const ToolSearchInput = document.getElementById("ToolSearchInput");
const CategoryFilterRow = document.getElementById("CategoryFilterRow");
const ToolCategoryContainer = document.getElementById("ToolCategoryContainer");
const EmptyResultsMessage = document.getElementById("EmptyResultsMessage");

let LastScrollPosition = window.scrollY;
let ActiveCategory = "All";

function ToggleFloatingMenuPanel() {
    FloatingMenuPanel.classList.toggle("FloatingMenuPanelOpen");
}

function CloseFloatingMenuPanel() {
    FloatingMenuPanel.classList.remove("FloatingMenuPanelOpen");
}

function HandleNavbarVisibility() {
    const CurrentScrollPosition = window.scrollY;
    if (
        CurrentScrollPosition > 140 &&
        CurrentScrollPosition > LastScrollPosition
    ) {
        FloatingNavbar.classList.add("NavigationHidden");
        CloseFloatingMenuPanel();
    } else {
        FloatingNavbar.classList.remove("NavigationHidden");
    }
    LastScrollPosition = CurrentScrollPosition;
}

function HandleScrollTopButtonVisibility() {
    if (window.scrollY > 560) {
        ScrollTopButton.classList.add("ScrollTopButtonVisible");
    } else {
        ScrollTopButton.classList.remove("ScrollTopButtonVisible");
    }
}

function ScrollToPageTop() {
    window.scrollTo({ top: 0, behavior: "smooth" });
}

function SetupInstallationTabs() {
    if (!InstallationTabs) {
        return;
    }
    const TabButtons = InstallationTabs.querySelectorAll(
        ".InstallationTabButton"
    );
    TabButtons.forEach(function (Button) {
        Button.addEventListener("click", function () {
            TabButtons.forEach(function (Item) {
                Item.classList.remove("InstallationTabButtonActive");
            });
            Button.classList.add("InstallationTabButtonActive");
            const TargetIdentifier = Button.getAttribute("data-target");
            document
                .querySelectorAll(".InstallationPanel")
                .forEach(function (Panel) {
                    Panel.classList.remove("InstallationPanelActive");
                });
            document
                .getElementById(TargetIdentifier)
                .classList.add("InstallationPanelActive");
        });
    });
}

function SetupCopyButtons() {
    document.querySelectorAll(".CopyButton").forEach(function (Button) {
        Button.addEventListener("click", function () {
            const CodeElement =
                Button.closest(".CodeBlock").querySelector("pre code, pre");
            const TextToCopy = CodeElement.innerText;
            navigator.clipboard.writeText(TextToCopy).then(function () {
                const OriginalContent = Button.innerHTML;
                Button.innerHTML = '<i class="fa-solid fa-check"></i>Copied';
                Button.classList.add("CopyButtonCopied");
                setTimeout(function () {
                    Button.innerHTML = OriginalContent;
                    Button.classList.remove("CopyButtonCopied");
                }, 1800);
            });
        });
    });
}

function ApplyToolFilters() {
    const SearchTerm = ToolSearchInput.value.trim().toLowerCase();
    const CategoryGroups =
        ToolCategoryContainer.querySelectorAll(".CategoryGroup");
    let VisibleToolCount = 0;

    CategoryGroups.forEach(function (Group) {
        const GroupCategory = Group.getAttribute("data-category");
        const MatchesCategory =
            ActiveCategory === "All" || GroupCategory === ActiveCategory;
        const ToolCards = Group.querySelectorAll(".ToolCard");
        let VisibleCardsInGroup = 0;

        ToolCards.forEach(function (Card) {
            const ToolName = Card.getAttribute("data-name");
            const ToolDescription = Card.querySelector(
                ".ToolCardDescription"
            ).innerText.toLowerCase();
            const MatchesSearch =
                SearchTerm === "" ||
                ToolName.includes(SearchTerm) ||
                ToolDescription.includes(SearchTerm);
            const ShouldShow = MatchesCategory && MatchesSearch;
            Card.classList.toggle("ToolGroupHidden", !ShouldShow);
            if (ShouldShow) {
                VisibleCardsInGroup += 1;
            }
        });

        Group.classList.toggle("ToolGroupHidden", VisibleCardsInGroup === 0);
        VisibleToolCount += VisibleCardsInGroup;
    });

    EmptyResultsMessage.classList.toggle(
        "EmptyResultsMessageVisible",
        VisibleToolCount === 0
    );
}

function SetupToolSearch() {
    if (!ToolSearchInput) {
        return;
    }
    ToolSearchInput.addEventListener("input", ApplyToolFilters);
}

function SetupCategoryFilters() {
    if (!CategoryFilterRow) {
        return;
    }
    const FilterButtons = CategoryFilterRow.querySelectorAll(
        ".CategoryFilterButton"
    );
    FilterButtons.forEach(function (Button) {
        Button.addEventListener("click", function () {
            FilterButtons.forEach(function (Item) {
                Item.classList.remove("CategoryFilterButtonActive");
            });
            Button.classList.add("CategoryFilterButtonActive");
            ActiveCategory = Button.getAttribute("data-category");
            ApplyToolFilters();
        });
    });
}

function SetupActiveSectionTracking() {
    const TrackedSections = Array.from(
        document.querySelectorAll("main section[id]")
    );
    const NavigationLinkByHash = {};
    document.querySelectorAll(".NavigationLink").forEach(function (Link) {
        NavigationLinkByHash[Link.getAttribute("href")] = Link;
    });
    const SidebarLinkBySection = {};
    document.querySelectorAll(".SidebarLink").forEach(function (Link) {
        SidebarLinkBySection[Link.getAttribute("data-section")] = Link;
    });

    const Observer = new IntersectionObserver(
        function (Entries) {
            Entries.forEach(function (Entry) {
                if (!Entry.isIntersecting) {
                    return;
                }
                const SectionIdentifier = Entry.target.getAttribute("id");
                document
                    .querySelectorAll(".NavigationLinkActive")
                    .forEach(function (Link) {
                        Link.classList.remove("NavigationLinkActive");
                    });
                document
                    .querySelectorAll(".SidebarLinkActive")
                    .forEach(function (Link) {
                        Link.classList.remove("SidebarLinkActive");
                    });
                const MatchingNavigationLink =
                    NavigationLinkByHash["#" + SectionIdentifier];
                if (MatchingNavigationLink) {
                    MatchingNavigationLink.classList.add(
                        "NavigationLinkActive"
                    );
                }
                const MatchingSidebarLink =
                    SidebarLinkBySection[SectionIdentifier];
                if (MatchingSidebarLink) {
                    MatchingSidebarLink.classList.add("SidebarLinkActive");
                }
            });
        },
        { rootMargin: "-40% 0px -50% 0px", threshold: 0 }
    );

    TrackedSections.forEach(function (Section) {
        Observer.observe(Section);
    });
}

function SetupFloatingMenuLinks() {
    FloatingMenuPanel.querySelectorAll(".NavigationLink").forEach(
        function (Link) {
            Link.addEventListener("click", CloseFloatingMenuPanel);
        }
    );
}

function SetupOutsideClickHandling() {
    document.addEventListener("click", function (Event) {
        const ClickedInsidePanel = FloatingMenuPanel.contains(Event.target);
        const ClickedToggleButton = NavigationMenuToggle.contains(Event.target);
        if (!ClickedInsidePanel && !ClickedToggleButton) {
            CloseFloatingMenuPanel();
        }
    });
}

window.addEventListener("scroll", function () {
    HandleNavbarVisibility();
    HandleScrollTopButtonVisibility();
});

NavigationMenuToggle.addEventListener("click", function (Event) {
    Event.stopPropagation();
    ToggleFloatingMenuPanel();
});

ScrollTopButton.addEventListener("click", ScrollToPageTop);

SetupInstallationTabs();
SetupCopyButtons();
SetupToolSearch();
SetupCategoryFilters();
SetupActiveSectionTracking();
SetupFloatingMenuLinks();
SetupOutsideClickHandling();
